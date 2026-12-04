#!/usr/bin/env python3
"""Design QA: validate a project's overlay plan against the component library and the design tokens.
Usage:  python3 qa/check_design.py overlays.json [--strict] [--out report.json]
        python3 qa/check_design.py --self-test        # every registered component must ship props schema, sample, preview and check.py

overlays.json = {
  "fps": 25, "frame": [1920,1080], "era": "current|legacy", "mode": "restrained|broad", "format": "16:9|9:16|news",
  "performer": false,                       # true only for an actor/performer guest (letterbox allowed, R-GFX-27/30)
  "shots": [{"start":0,"end":1.8,"type":"guest|host|broll|archive|black|card","face":[x0,y0,x1,y1]|null}],
  "overlays": [{"id":"c1","component":"word-stack-caption","start":0,"end":1.8,"props":{...}}]
}
Every component folder may ship check.py exposing  check(overlay, ctx) -> list[dict(sev, rule, msg)]  (sev FAIL or WARN).
Exit 0 = no FAIL (and no WARN with --strict)."""
import importlib.util, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
from jsonschema_lite import validate
TOK = json.loads((ROOT / "design/tokens.json").read_text())
TOKEN_HEX = {v["hex"].lower() for v in TOK["color"].values() if isinstance(v, dict) and "hex" in v}
for v in TOK["color"].values():
    for h in (v.get("range") or []) if isinstance(v, dict) else []: TOKEN_HEX.add(h.lower())
    if isinstance(v, dict) and "glow" in v: TOKEN_HEX.add(v["glow"].lower())
CAPTION_COMPONENTS = {"word-stack-caption", "host-question-caption", "number-display"}
f = lambda sev, rule, msg: {"sev": sev, "rule": rule, "msg": msg}

def load_check(name):
    p = ROOT / "components" / name / "check.py"
    if not p.exists(): return None
    spec = importlib.util.spec_from_file_location(f"chk_{name}", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return getattr(m, "check", None)

def walk_colors(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("color", "fill", "bg", "accent") and isinstance(v, str): out.append(v)
            walk_colors(v, out)
    elif isinstance(o, list):
        for x in o: walk_colors(x, out)

def check(plan):
    res = []
    fps = plan.get("fps", 25); era = plan.get("era", "current"); fmt = plan.get("format", "16:9"); mode = plan.get("mode", "restrained")
    if fps not in TOK["frame"]["fps_allowed"]: res.append(("-", f("WARN", "format", f"fps {fps} not in {TOK['frame']['fps_allowed']}")))
    ctx = {"fps": fps, "frame": plan.get("frame", [1920, 1080]), "era": era, "mode": mode, "format": fmt, "performer": plan.get("performer", False), "shots": plan.get("shots", []), "tokens": TOK}
    registry = {c["name"] for c in json.loads((ROOT / "components/registry.json").read_text())["components"]} if (ROOT / "components/registry.json").exists() else set()
    reds = set(); seen_ids = set()
    for o in plan.get("overlays", []):
        oid = o.get("id", "?")
        if oid in seen_ids: res.append((oid, f("FAIL", "plan", "duplicate overlay id")))
        seen_ids.add(oid)
        name = o.get("component")
        if name not in registry: res.append((oid, f("FAIL", "R-TRL-66", f"component '{name}' is not in the library: justify and register it, or delete it"))); continue
        if not (o.get("start", 0) < o.get("end", 0)): res.append((oid, f("FAIL", "plan", "start must be before end")))
        sch = json.loads((ROOT / "components" / name / "props.schema.json").read_text())
        for e in validate(o.get("props", {}), sch): res.append((oid, f("FAIL", "schema", e)))
        cols = []; walk_colors(o.get("props", {}), cols)
        for c in cols:
            if c in TOK["color"]: continue
            if re.fullmatch(r"#[0-9a-fA-F]{6}", c) and c.lower() in TOKEN_HEX: continue
            res.append((oid, f("WARN", "R-CAP-25..28", f"colour '{c}' is not a design token: colour must carry meaning")))
        if era == "legacy" and name in CAPTION_COMPONENTS: res.append((oid, f("FAIL", "R-CAP-01", "2022-format openings carry no captions")))
        if era == "current" and name == "bumper-2022": res.append((oid, f("FAIL", "R-GFX-06", "a 2024-26 opening never starts with the bumper")))
        if name == "letterbox-bars" and not ctx["performer"]: res.append((oid, f("FAIL", "R-GFX-30", "letterbox is for an actor or performer only")))
        if name == "lower-third-news" and fmt != "news": res.append((oid, f("FAIL", "R-GFX-08", "no name lower third in a guest trailer; news-style interviews only")))
        # shots the overlay sits on
        if name in CAPTION_COMPONENTS:
            for s in ctx["shots"]:
                if s["start"] < o["end"] and s["end"] > o["start"] and s.get("type") in ("black", "card") and name != "number-display":
                    res.append((oid, f("WARN", "R-CAP-05", f"caption overlaps a {s['type']} shot at {s['start']}-{s['end']} s")))
            for w in o.get("props", {}).get("words", []):
                if w.get("role") == "friction": reds.add((w.get("color") or "friction_red"))
        fn = load_check(name)
        if fn is None: res.append((oid, f("WARN", "qa", f"component '{name}' has no check.py")))
        else:
            for r in fn(o, ctx): res.append((oid, r))
    if len(reds) > 1: res.append(("-", f("FAIL", "R-CAP-25", f"more than one red in the episode: {sorted(reds)}")))
    return res

def self_test():
    reg = json.loads((ROOT / "components/registry.json").read_text())["components"]; bad = 0
    for c in reg:
        d = ROOT / "components" / c["name"]
        need = ["README.md", "template.html", "props.schema.json", "sample.props.json", "check.py", "preview.png"]
        miss = [n for n in need if not (d / n).exists()]
        if miss: bad += 1; print(f"FAIL {c['name']}: missing {miss}"); continue
        sample = json.loads((d / "sample.props.json").read_text()); sch = json.loads((d / "props.schema.json").read_text())
        errs = validate(sample, sch)
        if errs: bad += 1; print(f"FAIL {c['name']}: sample.props.json violates schema: {errs[:2]}"); continue
        fn = load_check(c["name"])
        out = fn({"id": "t", "component": c["name"], "start": 0, "end": 3, "props": sample}, {"fps": 25, "frame": [1920, 1080], "era": "current", "mode": "broad", "format": "16:9", "performer": True, "shots": [], "tokens": TOK})
        fails = [r for r in out if r["sev"] == "FAIL"]
        if fails: bad += 1; print(f"FAIL {c['name']}: its own sample fails its own checks: {fails[:2]}"); continue
        print(f"ok   {c['name']}")
    print(f"\n{len(reg)} components, {bad} failing"); return 1 if bad else 0

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--self-test" in a: sys.exit(self_test())
    plan = json.loads(pathlib.Path(a[0]).read_text()); res = check(plan)
    fails = [r for r in res if r[1]["sev"] == "FAIL"]; warns = [r for r in res if r[1]["sev"] == "WARN"]
    for oid, r in res: print(f"[{r['sev']}] {oid}: {r['rule']}: {r['msg']}")
    print(f"\n{len(plan.get('overlays', []))} overlays, {len(fails)} FAIL, {len(warns)} WARN")
    if "--out" in a: pathlib.Path(a[a.index("--out") + 1]).write_text(json.dumps([{"overlay": o, **r} for o, r in res], indent=1))
    sys.exit(1 if fails or ("--strict" in a and warns) else 0)
