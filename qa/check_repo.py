#!/usr/bin/env python3
"""Repository health check: front matter, broken relative links, unknown rule ids, leaks, component completeness.
Usage: python3 qa/check_repo.py   (exit 0 = healthy)"""
import json, pathlib, re, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
problems = []
rules = {r["id"] for r in json.loads((root / "reference/rules.json").read_text())} if (root / "reference/rules.json").exists() else set()
md = [p for p in root.rglob("*.md") if ".build" not in p.parts and "node_modules" not in p.parts]
for p in md:
    t = p.read_text(errors="ignore")
    rel = p.relative_to(root)
    if rel.parts[0] in ("docs", "reference", "playbooks", "process", "skills", "agents") and not t.startswith("---") and p.name not in ("README.md",):
        problems.append(f"{rel}: no front matter")
    for m in re.finditer(r"\]\((?!https?:|#|mailto:)([^)\s#]+)", t):
        tgt = (p.parent / m.group(1)).resolve()
        if not tgt.exists(): problems.append(f"{rel}: broken link {m.group(1)}")
    if rules:
        for rid in set(re.findall(r"\bR-[A-Z]{2,5}-\d{2}\b", t)):
            if rid not in rules and rel.parts[0] != "reference": problems.append(f"{rel}: unknown rule id {rid}")
r = subprocess.run([sys.executable, str(root / "qa/leak_scan.py"), str(root)], capture_output=True, text=True)
if r.returncode: problems.append("leak_scan: " + r.stdout.strip().splitlines()[-1] + "  (run qa/leak_scan.py for detail)")
r = subprocess.run([sys.executable, str(root / "tools/build_registry.py")], capture_output=True, text=True)
if r.returncode: problems.append("components: " + r.stdout.strip())
for p in problems[:200]: print("PROBLEM", p)
print(f"\n{len(md)} markdown files checked, {len(problems)} problem(s)")
sys.exit(1 if problems else 0)
