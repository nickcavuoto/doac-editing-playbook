#!/usr/bin/env python3
"""Validate every process schema against its example, then run the cross-file checks.

Usage:
  python3 process/validate.py                    check the shipped pairs in process/schemas and process/examples (11 pairs)
  python3 process/validate.py <project_dir>      check a real project: each artefact that exists and has a schema is validated,
                                                 then the semantic checks run (check_design, coverage, cross-file ids).
                                                 An artefact whose stage has not run yet is reported as SKIPPED and does not fail
                                                 the run; an artefact that exists but is invalid FAILS. variants/ is read from the
                                                 files <project>/variants/short-*.json, clip-*.json, carousel-*.json and
                                                 vertical-trailer.json
  python3 process/validate.py <project_dir> --require-all
                                                 the same, but every artefact must exist (use at G5, or in CI)
  python3 process/validate.py --self-test        prove the validator catches broken input (mutation tests)

Uses qa/jsonschema_lite.py (type, required, properties, enum, minimum, maximum, minItems, items). The schemas may only use
those keywords; a schema that uses another one is reported, because the lite validator would ignore it silently.
Exit 0 when nothing failed (skipped artefacts are not failures), 1 when something is invalid, missing under --require-all, or when
the folder holds no known artefact at all (probably the wrong folder), 2 when the folder does not exist.
"""
import copy, json, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
from jsonschema_lite import validate  # noqa: E402

SCHEMAS = ROOT / "process/schemas"
EXAMPLES = ROOT / "process/examples"
ALLOWED = {"$schema", "title", "description", "type", "required", "properties", "enum", "minimum", "maximum", "minItems", "items",
           "x-values", "default", "examples", "$comment"}
UNSUPPORTED = {"additionalProperties", "pattern", "$ref", "oneOf", "anyOf", "allOf", "not", "format", "minLength", "maxLength",
               "maxItems", "uniqueItems", "patternProperties", "const", "if", "then", "else", "definitions", "$defs"}
# pairs where the schema name differs from the project file name
FILE_FOR = {"coverage_decisions": "coverage_decisions.json"}
# stage that produces each artefact (process/AGENTIC-PROCESS.md section 3.1), used in the SKIPPED lines
STAGE = {"brief": "0", "words": "1", "story-plan": "3", "cut-plan": "4", "broll-plan": "5", "overlays": "6", "coverage": "6-8",
         "coverage_decisions": "6-8", "sound-plan": "7", "qa-report": "10-12", "variants": "14"}
VARIANT_GLOBS = ("short-*.json", "clip-*.json", "carousel-*.json", "vertical-trailer.json")
VARIANT_SKIP = (".overlays.json", ".captions.json", ".props.json")   # helper files that live next to the variants


def load(p):
    return json.loads(pathlib.Path(p).read_text())


def lint_schema(node, path="$"):
    """Report keywords the lite validator would silently ignore, and list-valued type (it crashes on those)."""
    out = []
    if not isinstance(node, dict):
        return out
    for k, v in node.items():
        if k in UNSUPPORTED:
            out.append(f"{path}: keyword '{k}' is not supported by jsonschema_lite")
        elif k not in ALLOWED and not k.startswith("x-"):
            out.append(f"{path}: unknown keyword '{k}'")
    if isinstance(node.get("type"), list):
        out.append(f"{path}: list-valued type crashes jsonschema_lite; omit type for a nullable field")
    for k, v in node.get("properties", {}).items():
        out += lint_schema(v, f"{path}.{k}")
    if "items" in node:
        out += lint_schema(node["items"], f"{path}[]")
    if "x-values" in node:
        out += lint_schema(node["x-values"], f"{path}.x-values")
    return out


def check_pair(name, schema, inst):
    errs = [f"{name}: {e}" for e in validate(inst, schema)]
    # x-values: per-value schema for objects keyed by id (used by coverage_decisions.json)
    for k, sub in schema.get("properties", {}).items():
        xv = sub.get("x-values")
        if xv and isinstance(inst.get(k), dict):
            for key, val in inst[k].items():
                errs += [f"{name}: {e}" for e in validate(val, xv, f"$.{k}[{key}]")]
    return errs


def semantic(project):
    """Cross-file checks that the lite schemas cannot express. Returns a list of problems."""
    P = []
    g = lambda n: load(project / n) if (project / n).exists() else None
    words, cut, broll, ov = g("words.json"), g("cut-plan.json"), g("broll-plan.json"), g("overlays.json")
    if words and cut:
        ids = {w["id"] for w in words["words"]}
        spk = {s["id"] for s in words.get("speakers", [])}
        for w in words["words"]:
            if w["t1"] < w["t0"]:
                P.append(f"words.json: {w['id']} ends before it starts")
            if spk and w.get("speaker") not in spk:
                P.append(f"words.json: {w['id']} has unknown speaker {w.get('speaker')}")
        for s in cut["shots"]:
            if s.get("first_word") and s["first_word"] not in ids:
                P.append(f"cut-plan.json: shot {s['id']} first_word {s['first_word']} is not in words.json")
            if s["end"] <= s["start"]:
                P.append(f"cut-plan.json: shot {s['id']} has no length")
        shots = sorted(cut["shots"], key=lambda s: s["start"])
        for a, b in zip(shots, shots[1:]):
            if abs(a["end"] - b["start"]) > 1e-6:
                P.append(f"cut-plan.json: gap or overlap between {a['id']} and {b['id']} ({a['end']} vs {b['start']})")
        tids = {t["id"] for t in cut.get("thoughts", [])}
        for s in cut["shots"]:
            if s.get("thought") and s["thought"] not in tids:
                P.append(f"cut-plan.json: shot {s['id']} names unknown thought {s['thought']}")
    if cut and broll:
        sid = {s["id"] for s in cut["shots"]}
        for it in broll["items"]:
            if it["shot"] not in sid:
                P.append(f"broll-plan.json: item {it['id']} names unknown shot {it['shot']}")
            if it.get("licence", {}).get("status") == "needs-clearance" and it.get("status") == "locked":
                P.append(f"broll-plan.json: item {it['id']} is locked but needs clearance")
    if cut and ov:
        a = [(s["start"], s["end"], s["type"]) for s in sorted(cut["shots"], key=lambda s: s["start"])]
        b = [(s["start"], s["end"], s["type"]) for s in ov["shots"]]
        if a != b:
            P.append("overlays.json: its shots list differs from cut-plan.json shots (start, end, type): rebuild it from the cut plan")
        if ov.get("fps") != cut.get("fps"):
            P.append("overlays.json fps differs from cut-plan.json fps")
    if ov:
        r = subprocess.run([sys.executable, str(ROOT / "qa/check_design.py"), str(project / "overlays.json")], capture_output=True, text=True)
        if r.returncode != 0:
            P.append("check_design.py failed on overlays.json:\n    " + "\n    ".join(r.stdout.strip().splitlines()[-6:]))
    # variants/*.json: word ids must exist, ranges must have length, shots must end where the variant says it ends
    vfiles = paths_for(project, "variants")
    ranges_by_short = {}
    for vf in vfiles:
        if not vf.exists():
            continue
        try:
            v = load(vf)
        except ValueError:
            continue
        for r in v.get("source", []) if isinstance(v, dict) else []:
            if r.get("src_end", 1) <= r.get("src_start", 0):
                P.append(f"{vf.name}: source range {r.get('id')} has no length")
            if words:
                ids = {w["id"] for w in words["words"]}
                for k in ("first_word", "last_word"):
                    if r.get(k) and r[k] not in ids:
                        P.append(f"{vf.name}: source range {r.get('id')} {k} {r[k]} is not in words.json")
            if v.get("product") == "short":
                ranges_by_short.setdefault(vf.name, []).append((r.get("src_start", 0), r.get("src_end", 0)))
        shots = v.get("shots", []) if isinstance(v, dict) else []
        if shots and v.get("duration_s") is not None and abs(max(s["end"] for s in shots) - v["duration_s"]) > 0.6:
            P.append(f"{vf.name}: duration_s {v['duration_s']} differs from the last shot end {max(s['end'] for s in shots)}")
    names = sorted(ranges_by_short)
    for i, a in enumerate(names):          # a note, not a failure: overlapping excerpts are a craft-default mistake
        for b in names[i + 1:]:
            for (s1, e1) in ranges_by_short[a]:
                for (s2, e2) in ranges_by_short[b]:
                    if s1 < e2 and s2 < e1:
                        print(f"NOTE: {a} and {b} share source time {max(s1, s2):.1f}-{min(e1, e2):.1f} s: three shorts should not reuse the same lines (craft default)")
    if (project / "coverage.json").exists():
        r = subprocess.run([sys.executable, str(ROOT / "qa/coverage.py"), "check", str(project), "--no-write"], capture_output=True, text=True)
        if r.returncode != 0:
            P.append("coverage.py check failed:\n    " + "\n    ".join(r.stdout.strip().splitlines()[-8:]))
    return P


def paths_for(project, name):
    """Files that hold artefact <name> in <project>. variants is one file per variant in <project>/variants/."""
    if name == "variants":
        if project == EXAMPLES:
            return [project / "variants.json"]
        d = project / "variants"
        found = []
        if d.is_dir():
            for g in VARIANT_GLOBS:
                found += [f for f in sorted(d.glob(g)) if not f.name.endswith(VARIANT_SKIP)]
        return found
    return [project / FILE_FOR.get(name, f"{name}.json")]


def rel(p):
    return p.relative_to(ROOT) if p.is_relative_to(ROOT) else p


def run_pairs(project, require_all=False, quiet=False):
    """Validate every artefact of <project> that has a schema. Returns (problems, n_checked, skipped_names)."""
    problems, n, skipped = [], 0, []
    example_mode = project == EXAMPLES
    for sp in sorted(SCHEMAS.glob("*.json")):
        name = sp.stem
        schema = load(sp)
        problems += [f"schema {name}: {e}" for e in lint_schema(schema)]
        existing = [p for p in paths_for(project, name) if p.exists()]
        if not existing:
            if example_mode or require_all:
                expect = project / "variants" / "short-01.json (or clip-*, carousel-*, vertical-trailer)" if name == "variants" and not example_mode else paths_for(project, name)[0]
                problems.append(f"no file for schema {name}: expected {expect}")
            else:
                skipped.append(name)
                if not quiet:
                    print(f"  SKIPPED {name:<20} not produced yet (stage {STAGE.get(name, '?')})")
            continue
        for ip in existing:
            try:
                inst = load(ip)
            except ValueError as e:
                problems.append(f"{name}: {rel(ip)} is not valid JSON: {e}")
                print(f"  FAIL {name:<20} {rel(ip)}")
                continue
            errs = check_pair(name, schema, inst)
            problems += errs
            n += 1
            if not quiet:
                print(f"  {'ok  ' if not errs else 'FAIL'} {name:<20} {rel(ip)}")
    return problems, n, skipped


def check_project(project, require_all=False, quiet=False):
    """The full project check used by main() and by the self-test: pairs, then the semantic layer."""
    problems, n, skipped = run_pairs(project, require_all, quiet)
    if n == 0 and project != EXAMPLES:
        problems.append(f"no known artefact file found in {project}: is this the project folder? (expected brief.json, words.json, cut-plan.json ...)")
    problems += semantic(project)
    return problems, n, skipped


def self_test():
    """Mutation tests: the validator must reject each of these."""
    bad = 0
    def expect_fail(label, name, mutate):
        nonlocal bad
        inst = copy.deepcopy(load(EXAMPLES / f"{name}.json"))
        mutate(inst)
        errs = check_pair(name, load(SCHEMAS / f"{name}.json"), inst)
        print(f"  {'ok  ' if errs else 'MISS'} {label}")
        bad += 0 if errs else 1
    expect_fail("brief without approver", "brief", lambda d: d.pop("approver"))
    expect_fail("brief with fps 29.97", "brief", lambda d: d.__setitem__("fps", 29.97))
    expect_fail("story plan with two hook candidates", "story-plan", lambda d: d["hook_candidates"].pop())
    expect_fail("story plan hook chosen by an agent", "story-plan", lambda d: d.__setitem__("chosen_by", "agent"))
    expect_fail("story plan low point at 20 percent", "story-plan", lambda d: d["low_point"].__setitem__("at_pct", 20))
    expect_fail("cut plan shot with unknown type", "cut-plan", lambda d: d["shots"][0].__setitem__("type", "montage"))
    expect_fail("overlays with unknown era", "overlays", lambda d: d.__setitem__("era", "retro"))
    expect_fail("coverage decision with a bad value", "coverage_decisions", lambda d: d["decisions"].__setitem__("shot:S001", {"decision": "MAYBE"}))
    expect_fail("qa report finding with unknown severity", "qa-report", lambda d: d["findings"][0].__setitem__("severity", "HUGE"))
    expect_fail("sound plan cue of unknown class", "sound-plan", lambda d: d["cues"][0].__setitem__("class", "wub"))
    expect_fail("words without speakers", "words", lambda d: d.pop("speakers"))
    expect_fail("variant with unknown product", "variants", lambda d: d.__setitem__("product", "gif"))
    expect_fail("variant without a tier", "variants", lambda d: d.pop("tier"))
    # the semantic layer: break a copy of the project and expect a complaint
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        for f in EXAMPLES.iterdir():
            if f.is_file():
                shutil.copy(f, t / f.name)
        cp = load(t / "cut-plan.json")
        cp["shots"][3]["start"] += 0.2
        (t / "cut-plan.json").write_text(json.dumps(cp))
        P = semantic(t)
        print(f"  {'ok  ' if P else 'MISS'} semantic checks notice a moved shot ({len(P)} problem(s))")
        bad += 0 if P else 1
        # a variant that names a word id the transcript does not have
        (t / "cut-plan.json").write_text((EXAMPLES / "cut-plan.json").read_text())
        v = load(EXAMPLES / "variants.json")
        v["source"][0]["first_word"] = "wz999"
        (t / "variants").mkdir()
        (t / "variants" / "short-01.json").write_text(json.dumps(v))
        P = semantic(t)
        ok = any("wz999" in x for x in P)
        print(f"  {'ok  ' if ok else 'MISS'} semantic checks notice an unknown word id in a variant")
        bad += 0 if ok else 1
    # project mode: a stage that has not run yet is SKIPPED (exit 0), a broken artefact still fails, an empty folder fails
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        shutil.copy(EXAMPLES / "words.json", t / "words.json")
        P, n, sk = check_project(t, quiet=True)
        ok = not P and n == 1 and "cut-plan" in sk
        print(f"  {'ok  ' if ok else 'MISS'} project with only words.json passes and skips the later stages ({len(sk)} skipped)")
        bad += 0 if ok else 1
        P, n, sk = check_project(t, require_all=True, quiet=True)
        ok = bool(P)
        print(f"  {'ok  ' if ok else 'MISS'} --require-all fails when artefacts are missing")
        bad += 0 if ok else 1
        w = load(t / "words.json")
        w.pop("speakers")
        (t / "words.json").write_text(json.dumps(w))
        P, n, sk = check_project(t, quiet=True)
        ok = bool(P)
        print(f"  {'ok  ' if ok else 'MISS'} an invalid artefact still fails when later stages are skipped")
        bad += 0 if ok else 1
    with tempfile.TemporaryDirectory() as t:
        P, n, sk = check_project(pathlib.Path(t), quiet=True)
        ok = bool(P)
        print(f"  {'ok  ' if ok else 'MISS'} an empty folder is reported, not silently passed")
        bad += 0 if ok else 1
    return bad


def main():
    a = sys.argv[1:]
    if "-h" in a or "--help" in a:
        print(__doc__)
        return 0
    if "--self-test" in a:
        bad = self_test()
        print("self-test:", "PASS" if not bad else f"{bad} MISSED")
        return 1 if bad else 0
    require_all = "--require-all" in a
    pos = [x for x in a if not x.startswith("--")]
    project = pathlib.Path(pos[0]).resolve() if pos else EXAMPLES
    if not project.is_dir():
        print(f"error: {project} is not a folder")
        return 2
    print(f"validating {project}")
    problems, n, skipped = check_project(project, require_all)
    if project == EXAMPLES:
        print("self-test of the validator:")
        bad = self_test()
        if bad:
            problems.append(f"validator self-test: {bad} mutation(s) not caught")
    for p in problems:
        print("PROBLEM:", p)
    sk = f", {len(skipped)} skipped (not produced yet: {', '.join(skipped)})" if skipped else ""
    print(f"{n} schema/example pairs checked{sk}, {len(problems)} problem(s) -> {'PASS' if not problems else 'FAIL'}")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
