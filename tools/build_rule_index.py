#!/usr/bin/env python3
"""Build reference/RULE-INDEX.md and reference/rules.json from the rule tables in reference/*.md.
Row format:  | R-XXX-NN | rule text | tier | basis | evidence | conditions |      Usage: python3 tools/build_rule_index.py"""
import json, pathlib, re, collections
root = pathlib.Path(__file__).resolve().parent.parent
rules = []
for f in sorted((root / "reference").glob("*.md")):
    if f.name == "RULE-INDEX.md": continue
    for line in f.read_text().splitlines():
        m = re.match(r"^\|\s*(R-[A-Z]+-\d+)\s*\|\s*(.*?)\s*\|\s*([ABC])\s*\|\s*(.*?)\s*\|", line)
        if m: rules.append({"id": m.group(1), "file": f.name, "rule": m.group(2), "tier": m.group(3), "basis": m.group(4)})
(root / "reference/rules.json").write_text(json.dumps(rules, indent=1))
by = collections.defaultdict(list)
for r in rules: by[r["id"].rsplit("-", 1)[0]].append(r)
out = ["---", "title: Rule index", f"summary: {len(rules)} rules, one line each, generated from the reference chapters", "status: generated - do not edit; run tools/build_rule_index.py", "---", "", "# Rule index", "",
       "| prefix | rules | A | B | C | chapter |", "|---|---|---|---|---|---|"]
for p, rs in sorted(by.items()):
    c = collections.Counter(r["tier"] for r in rs)
    out.append(f"| {p} | {len(rs)} | {c['A']} | {c['B']} | {c['C']} | [{rs[0]['file']}]({rs[0]['file']}) |")
out += ["", "## All rules", "", "| id | tier | rule (first 140 chars) | file |", "|---|---|---|---|"]
for r in rules: out.append(f"| {r['id']} | {r['tier']} | {r['rule'][:140].replace('|','/')} | {r['file']} |")
(root / "reference/RULE-INDEX.md").write_text("\n".join(out) + "\n")
print(len(rules), "rules;", {p: len(v) for p, v in sorted(by.items())})
