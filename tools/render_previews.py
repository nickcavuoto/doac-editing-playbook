#!/usr/bin/env python3
"""Re-render every component's preview PNGs from its preview.json manifest.
components/<name>/preview.json = {"size":"1280x720","previews":[{"out":"preview.png","props":"sample.props.json","t":1.5}, {"out":"preview-3.0.png","props":"sample.props.json","t":3.0}]}
Usage: python3 tools/render_previews.py [component ...]   (default: all). Then look at every PNG (a QA step, not optional)."""
import json, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
names = sys.argv[1:] or [d.name for d in sorted((root / "components").iterdir()) if d.is_dir() and not d.name.startswith("_")]
for n in names:
    d = root / "components" / n; m = d / "preview.json"
    if not m.exists(): print("no manifest:", n); continue
    spec = json.loads(m.read_text())
    for pv in spec["previews"]:
        r = subprocess.run([sys.executable, str(root / "components/_lib/render.py"), n, "--props", str(d / pv.get("props", "sample.props.json")), "--t", str(pv.get("t", 0)),
                            "--size", spec.get("size", "1280x720"), "--out", str(d / pv["out"])] + (["--transparent"] if pv.get("transparent") else []), capture_output=True, text=True)
        print(("ok  " if r.returncode == 0 else "FAIL"), n, pv["out"], r.stderr.strip()[-120:])
