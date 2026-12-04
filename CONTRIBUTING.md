---
title: Contributing
summary: How to add or correct a rule, component, skill or example without breaking the evidence discipline; which ledger file each rule prefix lives in; the checks to run.
status: stable
---

# Contributing

Changes are logged in [`CHANGELOG.md`](CHANGELOG.md): add a line under "Unreleased" for any change that alters a number, a decision table, a tier or a tool's behaviour. Wording fixes need no line.

## 1. Add or correct a rule

1. **Evidence first.** A rule needs an id (`R-XXX-NN`), a tier (A, B or C), a basis (Measured, Insider (single witness), Outside analysis, Outside rebuild, Reader inference, Craft default), evidence (public video id plus time) and conditions. Tier rules:
   - **A**: measured in two or more files, or measured plus an independent source. One insider across several interviews counts once.
   - **B**: one file measured, or one insider statement, or an outside claim with some evidence.
   - **C**: craft default, reader inference, or an outside claim with no evidence or contradicted by measurement. Never present a C rule as DOAC fact.
   - A sound finding read from loudness levels is "A, inferred from levels, not heard", never a heard fact. A font finding is about the class, not the family.
2. **Pick the file by prefix.** Add the row to the "Rules" table of the ledger that owns the prefix. The index and `rules.json` are generated from these tables; never edit them by hand.

   | prefix | topic | ledger file in `reference/` |
   |---|---|---|
   | R-TRL | trailer structure: hook, ident, loops, ending | `trailer-structure.md` |
   | R-CUT, R-BRL | cutting and B-roll | `cutting-and-broll.md` |
   | R-CAP | captions and type | `captions-and-type.md` |
   | R-GFX | graphics and transitions | `graphics-and-transitions.md` |
   | R-SND | sound and music | `sound-and-music.md` |
   | R-LOOK, R-TOOL | colour, look and tool recipes | `look-and-recipes.md` |
   | R-FMT, R-ROL, R-ING, R-EPI, R-DEL | format, roles, ingest, episode body, delivery | `format-and-workflow.md` |
   | R-STO, R-CLP, R-PKG, R-QA | story, clips and shorts, packaging, QA | `story-and-packaging.md` |

3. **Take the next id.** Find the highest number already used for that prefix (search the ledger, or `reference/RULE-INDEX.md`) and add one: if the highest trailer rule is number 68, the new one is number 69 (`R-TRL-` plus that number). Numbers are two digits until 99. Ids are stable: a corrected rule keeps its id, and an id is never reused for a different rule.
4. **Write the row** in the table's existing format, on one line:
   `| R-XXX-NN | the rule, imperative | A/B/C | basis | video id + time, numbers | conditions and caveats |`
5. **Cite it** in the chapters that use it (`docs/`, `playbooks/`, `skills/`) with the tier in brackets, for example `[A] (R-TRL-01)`. `qa/check_repo.py` fails on a cited id that does not exist.
6. **Fixing a measurement:** change the rule row in `reference/`, and list every doc and component that cites the rule so the numbers match.
7. **Closing a gap:** the gaps in [`docs/18-glossary-and-sources.md`](docs/18-glossary-and-sources.md) are an invitation. Measure, then promote rules from B to A with the new evidence.

## 2. Never ship private or third-party media

No frames, audio or transcripts of third-party videos. Cite video id plus timestamp. Quote at most one short phrase (under 15 words) per source. No font files, no paid-library names, no personal or private paths. `qa/leak_scan.py` enforces the generic checks; you may keep your own list of names to block in `qa/private-patterns.txt` (gitignored; see `qa/private-patterns.example.txt`).

## 3. Components

A component needs `README.md`, `template.html`, `props.schema.json`, `sample.props.json`, `check.py` and `preview.png`. `check.py` must encode every numeric rule and pass its own sample. The steps are in [`components/README.md`](components/README.md). After adding one, run `python3 tools/build_design_reference.py` so it appears in `design/design-reference.html`.

## 4. Run the checks before every pull request

```bash
python3 tools/build_rule_index.py && python3 tools/build_registry.py
python3 qa/check_repo.py          # links, front matter, rule ids, leaks, components
python3 qa/check_design.py --self-test
python3 process/validate.py
```

`qa/check_repo.py` exits 0 only when the repository is healthy. It rewrites `components/registry.json` as a side effect, which is expected.
