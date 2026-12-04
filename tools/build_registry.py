#!/usr/bin/env python3
"""Scan components/*/ and write components/registry.json (name, summary, rules, tier, status, files present).
Fails (exit 1) if a component folder is missing a required file.  Usage: python3 tools/build_registry.py"""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
REQ = ["README.md", "template.html", "props.schema.json", "sample.props.json"]
reg, bad = [], 0
for d in sorted((root / "components").iterdir()):
    if not d.is_dir() or d.name.startswith("_"): continue
    miss = [f for f in REQ if not (d / f).exists()]
    fm = {}
    if (d / "README.md").exists():
        m = re.match(r"---\n(.*?)\n---", (d / "README.md").read_text(), re.S)
        if m:
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1); fm[k.strip()] = v.strip()
    if miss: bad += 1; print(f"MISSING {d.name}: {miss}")
    reg.append({"name": d.name, "summary": fm.get("summary", ""), "rules": fm.get("rules", ""), "tier": fm.get("tier", ""), "status": fm.get("status", ""), "missing": miss})
(root / "components/registry.json").write_text(json.dumps({"count": len(reg), "components": reg}, indent=1))
print(f"{len(reg)} components registered; {bad} incomplete")
sys.exit(1 if bad else 0)
