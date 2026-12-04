#!/usr/bin/env python3
"""Coverage gate (G2): every registered component, every shot, every sound class, every colour step, every packaging
item and every variant gets an explicit decision before anything heavy renders.

  python3 qa/coverage.py init  <project_dir> [--skeleton]   write coverage.json + COVERAGE.md (and registry.pinned.json if absent)
  python3 qa/coverage.py check <project_dir> [--strict] [--no-write] [--out summary.json]
  python3 qa/coverage.py stamp <project_dir>                write based_on hashes into the plan files (run after a plan is reviewed)

Project files read:  cut-plan.json (shots), components/registry.json or <project>/registry.pinned.json (components),
  coverage_decisions.json (row id -> {decision, code, reason, ref}), and, when present, overlays.json, broll-plan.json,
  sound-plan.json, brief.json, colour-notes.md, packaging.md for cross-checks.

Decision file:  {"project": "...", "decisions": {"component:word-stack-caption": {"decision": "USE"},
                 "shot:S004": {"decision": "SKIP", "code": "a", "reason": "searched the line for \"a place or a number\": none"},
                 "shot:S005..S009": {...}}}          # a range key applies one decision to consecutive shots

SKIP codes:  a = nothing in the story calls for it (the reason must quote what you searched for, in double quotes)
             b = it would cover the face
             c = it collides with a stronger item (name it in "ref")
             d = not built or not verified (say which)
             e = the evidence tier is C and the director did not opt in (brief.json tier_c_opt_in)
Components default to USE: a built component with no decision is treated as USE, and then it must appear in overlays.json.
A component that is not built (missing files in the registry) can only be SKIPped with code d.
Exit 0 only when every row is decided and no cross-check fails."""
import datetime, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
from jsonschema_lite import validate  # noqa: E402

CODES = {"a": "nothing in the story calls for it (quote what you searched for)", "b": "it would cover the face",
         "c": "it collides with a stronger item (name it)", "d": "not built or not verified",
         "e": "evidence tier C and the director did not opt in"}
CAPTION_COMPONENTS = {"word-stack-caption", "host-question-caption", "number-display"}
LAYER_TYPES = {"broll", "archive", "card", "black"}

# (id, label, tier, rules)
SOUND = [
    ("music-bed", "Music bed from a licensed library, genre chosen first", "B", "R-SND-01, R-SND-02, R-SND-03, R-SND-06"),
    ("near-silence-before-hit", "0.2-2.7 s of near silence before the name hit or a section change", "A", "R-SND-07, R-TRL-39"),
    ("name-hit", "Hit of +15 to +25 dB on the name moment", "A", "R-SND-07, R-TRL-22"),
    ("thin-before-black", "Last 2-9 s thinned to -30 to -46 dBFS before the black", "A", "R-SND-08"),
    ("boom-on-black", "Sub-bass boom on the first black frame, low-frequency only", "A", "R-SND-09, R-SND-10, R-SND-13"),
    ("host-handoff", "Host or ident audio within 0.3 s of the black ending", "A", "R-SND-11"),
    ("sfx", "Sound effects: risers, hits, whooshes, shutters", "C", "R-SND-32, R-SND-33, R-SND-34, R-SND-36"),
    ("voice-chain", "Dialogue clean-up chain (raw audio only)", "C", "R-SND-44, R-SND-42"),
    ("loudness-master", "Master near -15 LUFS, LRA 4-8, true peak at or below -0.5 dBTP", "A", "R-SND-37, R-SND-38, R-SND-39"),
]
COLOUR = [
    ("grade-per-episode", "Grade to this episode's own set; no shared LUT", "A", "R-LOOK-02"),
    ("low-key-guest", "Face the brightest thing, background darker, warm skin", "A", "R-LOOK-01"),
    ("vignette", "Vignette on interview shots and archive stills", "A", "R-LOOK-04"),
    ("host-message-grade", "Host message darker and warmer than the interview", "B", "R-LOOK-03"),
    ("beat-colour", "Black and white or desaturation on the ident or low point; colour returns on the hopeful line", "A", "R-LOOK-06"),
    ("native-broadcast-colour", "Broadcast and TV clips left in native colour", "B", "R-LOOK-05"),
    ("stock-tint", "One dominant tint per beat on stock; no raw stock", "A", "R-LOOK-08, R-LOOK-18"),
    ("archive-degrade", "Archive treated as degraded media; chromatic offset on treated stills", "A", "R-LOOK-07, R-LOOK-09"),
    ("no-interview-grain", "No grain on interview footage", "A", "R-LOOK-10"),
    ("light-leak", "One to three light leaks or flares of about 0.4 s", "A", "R-LOOK-11"),
    ("deliberate-imperfection", "One deliberate imperfection per hook", "A", "R-LOOK-13"),
    ("ai-footage-match", "Real footage graded toward AI footage; AI footage animated", "B", "R-LOOK-16, R-LOOK-17"),
    ("report-before-after", "Every change beyond the approved grade is sent as a before and after, never applied unasked", "-", "chapter 11 step 14"),
]
PACKAGING = [
    ("thumbnail", "Thumbnail 1280 x 720: black ground, two faces, one red box, 4-8 words", "A", "R-PKG-02, R-PKG-06, R-PKG-07, R-PKG-09"),
    ("title", "Title 'Name: claim! claim!', 86-98 characters in the 2025-26 look", "A", "R-PKG-11, R-PKG-12"),
    ("description", "Description in the 8-part order, 2,441-3,532 characters", "A", "R-PKG-18, R-PKG-19"),
    ("chapters", "Chapters: Intro at 0:00, stamps on the host-question cut, list equals the field", "A", "R-PKG-22, R-PKG-23, R-PKG-25"),
    ("tags", "Tag set", "A", "R-PKG-21"),
    ("release-slot", "Release on a Monday or Thursday about 08:00 UK", "A", "R-PKG-28"),
    ("private-link-check", "Private-link upload checked for monetisation flags", "B", "R-DEL-06"),
    ("test-variants", "Thumbnail test variants, one variable at a time", "B", "R-PKG-14, R-QA-07"),
    ("dubs", "Dubbed audio tracks and the on-screen notice", "B", "R-DEL-03"),
    ("end-screen", "End screen or end card", "B", "R-EPI-16"),
]
VARIANTS = [
    ("vertical-9x16", "9:16 version of the trailer (the 'ratios' pass; no DOAC values exist)", "C", "R-DEL-08, R-CLP-17"),
    ("short", "Vertical short, System 1 or System 2 (never a blend)", "B", "R-CLP-12, R-CLP-18"),
    ("clip", "Clips-channel style 16:9 clip of 4:07-5:20", "B", "R-CLP-02, R-CLP-03, R-CLP-04"),
    ("carousel", "Static carousel from the story plan (craft default, no DOAC measurement)", "C", "R-DEL-08"),
]
PLAN_UPSTREAM = {"cut-plan.json": ["story-plan.json", "words.json"], "broll-plan.json": ["cut-plan.json"],
                 "overlays.json": ["cut-plan.json", "broll-plan.json"], "sound-plan.json": ["cut-plan.json"]}


def load(p, default=None):
    p = pathlib.Path(p)
    return json.loads(p.read_text()) if p.exists() else default


def sha12(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.exists() else ""


def tier_letter(s):
    s = (s or "").strip()
    return s[0] if s[:1] in ("A", "B", "C") else ("-" if s == "-" else "?")


def registry(project):
    pinned = project / "registry.pinned.json"
    return load(pinned) if pinned.exists() else load(ROOT / "components/registry.json", {"components": []})


def build_rows(project):
    rows = []
    for c in registry(project)["components"]:
        built = not c.get("missing")
        rows.append({"id": f"component:{c['name']}", "kind": "component", "label": c.get("summary", "")[:110], "tier": tier_letter(c.get("tier")),
                     "rules": c.get("rules", ""), "default": "USE" if built else None, "built": built,
                     "verified": str(c.get("status", "")).startswith("tested"),
                     "question": "Does this component appear in overlays.json at least once? USE = yes. SKIP = no, with a code."})
    cp = load(project / "cut-plan.json", {"shots": []})
    for s in cp.get("shots", []):
        rows.append({"id": f"shot:{s['id']}", "kind": "shot", "label": f"{s['id']} {s.get('type','?')} {s.get('angle','')} {s['start']:.2f}-{s['end']:.2f} s".replace("  ", " "),
                     "tier": "-", "rules": "R-BRL-01, R-BRL-02", "default": None, "built": True, "verified": True,
                     "question": "Does something in the story call for a designed layer on this shot (B-roll, archive, graphic, effect, splice cover)? USE = yes, cite its id in ref. SKIP = no, with a code."})
    for kind, table, q in (("sound", SOUND, "Is this sound class in sound-plan.json? USE = yes. SKIP = no, with a code."),
                           ("colour", COLOUR, "Is this look step done by hand, or reported as before and after, and written in colour-notes.md? USE = yes. SKIP = no, with a code. Never auto-applied."),
                           ("packaging", PACKAGING, "Is this item written up in packaging.md? USE = yes. SKIP = no, with a code."),
                           ("variant", VARIANTS, "Will this variant be made in stage 14? USE = yes. SKIP = no, with a code.")):
        for i, label, tier, rules in table:
            rows.append({"id": f"{kind}:{i}", "kind": kind, "label": label, "tier": tier, "rules": rules, "default": None, "built": True,
                         "verified": True, "question": q})
    return rows


def md_cell(s):
    return str(s).replace("|", "/")


def write_md(project, rows, decisions=None, summary=None, stamp_inputs=None):
    decisions = decisions or {}
    out = ["---", f"title: Coverage table for {project.name}",
           "summary: One row per registered component, shot, sound class, colour step, packaging item and variant; each must be USE or SKIP with a code before the gate (G2) opens",
           "status: generated by qa/coverage.py; do not edit by hand, edit coverage_decisions.json",
           "evidence tier mix: tier letters per row come from the component registry or the rule ledger; shot rows carry no tier", "---", "",
           f"# Coverage table: {project.name}", ""]
    if summary:
        out += [f"Result: {'PASS' if summary['ok'] else 'FAIL'}. USE {summary['use']}, SKIP {summary['skip']} "
                f"(by code: " + ", ".join(f"{k} {v}" for k, v in sorted(summary['by_code'].items())) + f"), undecided {summary['undecided']}.", ""]
    out += ["SKIP codes: " + "; ".join(f"**{k}** {v}" for k, v in CODES.items()) + ".", ""]
    for kind in ("component", "shot", "sound", "colour", "packaging", "variant"):
        kr = [r for r in rows if r["kind"] == kind]
        if not kr:
            continue
        out += [f"## {kind} ({len(kr)})", "", "| row | what | tier | rules | decision | code | reason |", "|---|---|---|---|---|---|---|"]
        for r in kr:
            d = decisions.get(r["id"])
            if d:
                dec, code, reason = d["decision"] + (" (default)" if d.get("defaulted") else ""), d.get("code", ""), d.get("reason", "")
            else:
                dec, code, reason = "", "", ""
            out.append(f"| {r['id']} | {md_cell(r['label'])} | {r['tier']} | {md_cell(r['rules'])} | {dec} | {code} | {md_cell(reason)[:160]} |")
        out.append("")
    (project / "COVERAGE.md").write_text("\n".join(out) + "\n")


def cmd_init(project, skeleton):
    if not (project / "cut-plan.json").exists():
        print(f"no cut-plan.json in {project}: build the dialogue foundation first (stage 4)")
        return 1
    if not (project / "registry.pinned.json").exists():
        (project / "registry.pinned.json").write_text(json.dumps(load(ROOT / "components/registry.json", {"components": []}), indent=1))
        print("pinned the component registry to registry.pinned.json")
    rows = build_rows(project)
    cov = {"project": project.name, "generated": datetime.date.today().isoformat(),
           "inputs": {"cut-plan.json": sha12(project / "cut-plan.json"), "registry.pinned.json": sha12(project / "registry.pinned.json")},
           "rows": rows}
    (project / "coverage.json").write_text(json.dumps(cov, indent=1))
    write_md(project, rows)
    if skeleton and not (project / "coverage_decisions.json").exists():
        sk = {"project": project.name, "decisions": {r["id"]: {"decision": "", "code": "", "reason": ""} for r in rows if r["default"] is None}}
        (project / "coverage_decisions.json").write_text(json.dumps(sk, indent=1))
        print("wrote a skeleton coverage_decisions.json (components default to USE and are not listed)")
    by = {}
    for r in rows:
        by[r["kind"]] = by.get(r["kind"], 0) + 1
    print(f"{len(rows)} rows: " + ", ".join(f"{k} {v}" for k, v in by.items()))
    return 0


def expand(decisions, rows):
    ids = [r["id"] for r in rows]
    out, problems = {}, []
    for key, val in decisions.items():
        m = re.fullmatch(r"shot:(\S+?)\.\.(\S+)", key)
        if m:
            a, b = f"shot:{m.group(1)}", f"shot:{m.group(2)}"
            if a not in ids or b not in ids:
                problems.append(f"range key {key}: unknown shot id")
                continue
            i, j = ids.index(a), ids.index(b)
            for rid in ids[min(i, j):max(i, j) + 1]:
                if rid.startswith("shot:"):
                    out[rid] = dict(val)
        else:
            out[key] = dict(val)
    return out, problems


def overlap(a0, a1, b0, b1):
    return a0 < b1 and a1 > b0


def check_project(project, strict=False, write=True):
    P, F = [], []   # warnings, failures
    cov = load(project / "coverage.json")
    if not cov:
        return {"ok": False, "fail": ["coverage.json missing: run `python3 qa/coverage.py init <project>`"], "warn": [], "use": 0, "skip": 0, "undecided": 0, "by_code": {}}
    rows = cov["rows"]
    for name in ("cut-plan.json", "registry.pinned.json"):
        if cov["inputs"].get(name) != sha12(project / name):
            F.append(f"stale: {name} changed since `init`; re-run init and decide the new rows")
    raw = load(project / "coverage_decisions.json")
    if raw is None:
        F.append("coverage_decisions.json missing")
        raw = {"decisions": {}}
    schema = load(ROOT / "process/schemas/coverage_decisions.json")
    if schema:
        for e in validate(raw, schema):
            F.append(f"coverage_decisions.json {e}")
        vs = schema["properties"]["decisions"].get("x-values")
        for k, v in raw.get("decisions", {}).items():
            if vs:
                for e in validate(v, vs, f"$.decisions[{k}]"):
                    F.append(f"coverage_decisions.json {e}")
    decisions, probs = expand(raw.get("decisions", {}), rows)
    F += probs
    by_id = {r["id"]: r for r in rows}
    for k in decisions:
        if k not in by_id:
            F.append(f"decision for unknown row {k}")
    brief = load(project / "brief.json", {})
    opt_in = set(brief.get("tier_c_opt_in", []))
    overlays = load(project / "overlays.json")
    broll = load(project / "broll-plan.json")
    soundp = load(project / "sound-plan.json")
    cutp = load(project / "cut-plan.json", {"shots": []})
    used_components = {o.get("component") for o in overlays.get("overlays", [])} if overlays else None
    layer_ids = set()
    layers = []   # (start, end, id)
    if broll:
        for it in broll.get("items", []):
            layer_ids.add(it["id"]); layers.append((it.get("start", 0), it.get("end", 0), it["id"]))
    if overlays:
        for o in overlays.get("overlays", []):
            layer_ids.add(o["id"])
            if o.get("component") not in CAPTION_COMPONENTS:
                layers.append((o["start"], o["end"], o["id"]))
    for sp in cutp.get("splices", []):
        layer_ids.add(sp["id"]); layers.append((sp.get("at_s", 0), sp.get("at_s", 0) + sp.get("cover_len_s", 0), sp["id"]))
    shot_by_id = {s["id"]: s for s in cutp.get("shots", [])}
    sound_classes = {c.get("class") for c in soundp.get("cues", [])} if soundp else None
    use = skip = undecided = 0
    by_code = {}
    final = {}
    for r in rows:
        rid = r["id"]
        d = decisions.get(rid)
        defaulted = False
        if (not d or not d.get("decision")) and r["default"] == "USE":
            d, defaulted = {"decision": "USE"}, True
        if not d or not d.get("decision"):
            undecided += 1
            F.append(f"{rid}: undecided")
            continue
        dec, code, reason, ref = d["decision"], d.get("code", ""), d.get("reason", ""), d.get("ref", "")
        final[rid] = dict(d, defaulted=defaulted)
        if dec == "USE":
            use += 1
            if code:
                F.append(f"{rid}: USE must not carry a code")
            if r["kind"] == "component":
                if not r["built"]:
                    F.append(f"{rid}: USE but the component is not built (SKIP with code d)")
                elif not r["verified"]:
                    P.append(f"{rid}: component status is not 'tested'; verify it before the render")
                if used_components is None:
                    P.append(f"{rid}: overlays.json missing, cannot confirm USE")
                elif rid.split(":", 1)[1] not in used_components:
                    F.append(f"{rid}: {'default ' if defaulted else ''}USE but no overlay in overlays.json uses it: place it or SKIP with a code")
            elif r["kind"] == "shot":
                sid = rid.split(":", 1)[1]
                if not ref:
                    F.append(f"{rid}: USE needs ref (id of the broll item, overlay or splice that is the layer)")
                elif layer_ids and ref not in layer_ids:
                    F.append(f"{rid}: ref {ref} not found in broll-plan.json, overlays.json or cut-plan.json splices")
                else:
                    s = shot_by_id.get(sid)
                    hit = [l for l in layers if l[2] == ref and s and overlap(l[0], l[1], s["start"], s["end"])]
                    if layers and s and not hit and s.get("type") not in LAYER_TYPES:
                        P.append(f"{rid}: ref {ref} does not overlap this shot in time")
            elif r["kind"] == "sound" and sound_classes is not None and rid.split(":", 1)[1] not in sound_classes:
                F.append(f"{rid}: USE but sound-plan.json has no cue of this class")
        elif dec == "SKIP":
            skip += 1
            by_code[code or "?"] = by_code.get(code or "?", 0) + 1
            if code not in CODES:
                F.append(f"{rid}: SKIP needs a code a-e")
                continue
            if len(reason.strip()) < 12:
                F.append(f"{rid}: SKIP needs a reason of at least 12 characters")
            if code == "a" and not re.search(r'["“].{2,}?["”]', reason):
                F.append(f"{rid}: code a must quote what you searched for, in double quotes")
            if code == "c" and not ref:
                F.append(f"{rid}: code c must name the stronger item in ref")
            if code == "e" and (r["tier"] != "C" or rid in opt_in):
                F.append(f"{rid}: code e is only for tier C rows the director did not opt in to (tier {r['tier']}, opted in: {rid in opt_in})")
            if code != "d" and r["kind"] == "component" and not r["built"]:
                F.append(f"{rid}: component is not built; the only honest SKIP is d")
            if r["kind"] == "component" and used_components and rid.split(":", 1)[1] in used_components:
                F.append(f"{rid}: SKIP but overlays.json uses it")
            if r["kind"] == "sound" and sound_classes is not None and rid.split(":", 1)[1] in sound_classes:
                F.append(f"{rid}: SKIP but sound-plan.json has a cue of this class")
            if r["kind"] == "shot":
                s = shot_by_id.get(rid.split(":", 1)[1], {})
                if s.get("type") in LAYER_TYPES:
                    F.append(f"{rid}: the shot is itself a {s['type']} layer; it cannot be SKIP")
                hit = [l[2] for l in layers if overlap(l[0], l[1], s.get("start", 0), s.get("end", 0))]
                if hit:
                    F.append(f"{rid}: SKIP but {', '.join(hit)} already sits on this shot")
        else:
            F.append(f"{rid}: decision must be USE or SKIP")
    for kind, f in (("colour", "colour-notes.md"), ("packaging", "packaging.md")):
        if any(k.startswith(kind + ":") and v.get("decision") == "USE" for k, v in final.items()) and not (project / f).exists():
            P.append(f"{kind} rows are USE but {f} does not exist")
    for fn, ups in PLAN_UPSTREAM.items():
        d = load(project / fn)
        if not d:
            continue
        bo = d.get("based_on")
        if not bo:
            P.append(f"{fn}: no based_on stamp (run `stamp` after review)")
            continue
        for up in ups:
            if up in bo and bo[up] != sha12(project / up):
                F.append(f"stale: {fn} was built on an older {up}; review it and run `stamp`")
    ok = not F and not (strict and P)
    summary = {"ok": ok, "project": project.name, "rows": len(rows), "use": use, "skip": skip, "undecided": undecided, "by_code": by_code, "fail": F, "warn": P}
    if write:
        write_md(project, rows, final, summary)
    return summary


def cmd_check(project, strict, write, outp):
    s = check_project(project, strict, write)
    for m in s["fail"]:
        print(f"[FAIL] {m}")
    for m in s["warn"]:
        print(f"[WARN] {m}")
    codes = ", ".join(f"{k} {v}" for k, v in sorted(s["by_code"].items())) or "none"
    print(f"\n{s['rows']} rows: USE {s['use']}, SKIP {s['skip']} (by code: {codes}), undecided {s['undecided']}; "
          f"{len(s['fail'])} FAIL, {len(s['warn'])} WARN -> {'PASS' if s['ok'] else 'FAIL'}")
    if outp:
        pathlib.Path(outp).write_text(json.dumps(s, indent=1))
    return 0 if s["ok"] else 1


def cmd_stamp(project):
    for fn, ups in PLAN_UPSTREAM.items():
        p = project / fn
        d = load(p)
        if not d:
            continue
        d["based_on"] = {u: sha12(project / u) for u in ups if (project / u).exists()}
        p.write_text(json.dumps(d, indent=1))
        print(f"stamped {fn}: {d['based_on']}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("init", "check", "stamp"):
        print(__doc__)
        sys.exit(2)
    proj = pathlib.Path(a[1]).resolve()
    if a[0] == "init":
        sys.exit(cmd_init(proj, "--skeleton" in a))
    if a[0] == "stamp":
        sys.exit(cmd_stamp(proj))
    sys.exit(cmd_check(proj, "--strict" in a, "--no-write" not in a, a[a.index("--out") + 1] if "--out" in a else None))
