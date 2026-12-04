---
title: Completeness audit
summary: Evidence that nothing from the source rule ledgers and the master SOP was dropped in the public repository, the topic-by-topic coverage check, the gaps found and how each was closed, and what is left open.
status: audit record, 2026-12-03; re-run the scripts described here after large edits
evidence tier mix: not applicable (audit of coverage, not a claim about DOAC)
---

# Completeness audit

Scope: the 467-rule ledger, the 18 SOP chapters (S1-S18), the recipes (P1-P6, T1-T25, L12, Trailer A-C, Cutting 1-12, Story 1-10), the calibration file, and the topic list of the brief (instructions, references, examples, individual skills, agentic process, short-form, trailer, 16:9, 9:16, carousels, production, editing, scripting and quote harvesting, zoom-ins, colour grading, sound design and style, packaging and thumbnails, export, QA, design components). Components under `components/` were out of scope and untouched.

## 1. Rule coverage

Method: parsed every `| R-XXX-NN |` row in the eight source ledgers and in `reference/*.md`; compared id sets, then compared tier, basis and every number in each row; compared `reference/rules.json` with the ledger rows.

| check | result |
|---|---|
| rule ids in source ledgers / in repo ledgers | 467 / 467, none missing, none extra |
| 17 prefixes (TRL 68, GFX 55, CAP 50, SND 44, CUT 35, PKG 29, BRL 24, STO 24, QA 22, LOOK 21, CLP 20, EPI 19, TOOL 15, ROL 13, FMT 10, ING 10, DEL 8) | all present |
| tier and basis, all 467 rows | identical |
| numbers in the rule text, all 467 rows (digit-token multiset) | identical |
| full row text, all 467 rows | 463 identical; 4 differ only by neutral rewording (R-DEL-07 and R-ING-02 "our copy" to "the measured file"; R-GFX-19 and R-GFX-28 "prior art" to "an earlier informal note") |
| `rules.json` against the ledger rows | 0 mismatches |
| hand spot-check, 49 rules, up to 3 per prefix chosen at random among rules with seconds, LUFS, dB, %, fps, px or ms (for example R-SND-09 boom -11.7 to -22.7 dBFS, R-DEL-07 608x1080, R-TRL-04, R-CUT-02, R-PKG-11 69-99 characters, R-EPI-15, R-BRL-04) | 49 of 49 identical |
| non-rule prose in the eight ledgers (decision tables, recipes, gaps, 1,140 lines) | 954 identical; the 186 that differ are the screenshot file lists (replaced by [frame-index.md](frame-index.md) as the brief requires) and one "disagreement with prior art" note (kept as neutral wording in the gaps list) |

`R-THUMB-nn` and similar ids in the evidence column of the packaging rows are source finding ids from the original study, not rule ids; they are not defined in any ledger (they were not in the private ledgers either). Left as written.

## 2. Chapter coverage (S1-S18)

Method: for each SOP chapter compared every non-empty line of 25 or more characters (1,390 lines, screenshot subsections excluded) against its `docs/NN-*.md` by token overlap, then re-checked every line with numbers for numbers that appear nowhere in the chapter; compared all five sub-headings of every chapter.

| check | result |
|---|---|
| chapters with all sub-headings (Inputs, Steps, Decision points, Checks, Common mistakes, Gaps) | 18 of 18 |
| lines with no counterpart | 31, all accounted for: 12 "Goal / Time budget / Evidence" intro lines that the public chapters split into separate paragraphs (reformatting); 3 pointers to private folders, scripts or nine private chapters (S1, S16, S18), replaced by repository paths; 1 S10 line naming paid music services (public text says "a licensed music library"); 15 lines of the private "skills and tools in this workspace" inventory in S17 (private tooling, intentionally not carried) |
| numbers present in a source line and missing from the whole public chapter | 0 real losses (2 hits: "Opus 4.5" in a model name, replaced by "an LLM assistant") |
| front matter (S0: contents, trailer quick-path table, evidence legend, two eras, deliverables, pipeline at a glance, terms) | all present in [docs/00](../docs/00-start-here.md) |
| recipes P1-P6, T1-T25, L12 | all 32 present in [docs/17](../docs/17-tool-recipes.md); the index of all of them is in [playbooks/recipes.md](../playbooks/recipes.md) Part 4 |
| Trailer A-C, Cutting 1-12, Story 1-10 | all lines present in [playbooks/recipes.md](../playbooks/recipes.md) (18, 55 and 10 recipe lines checked) |
| `qa/trailer_calibration.json` | identical to the source |
| source index (S18): sources, host and insider witness status | all source ids present in [docs/18](../docs/18-glossary-and-sources.md) |

## 3. Topic coverage

| topic | where it is covered | status before this audit | action |
|---|---|---|---|
| instructions, references | [README](../README.md), [docs/00-18](../docs/00-start-here.md), [reference/](../reference/RULE-INDEX.md) | complete | none |
| examples | `process/examples/` existed; the top-level `examples/` folder was empty and unlinked | gap | added [examples/README.md](../examples/README.md) |
| individual skills | 17 skills | complete | added a playbook pointer to six skills |
| agentic process A-Z | [process/AGENTIC-PROCESS.md](../process/AGENTIC-PROCESS.md) | complete | linked to playbooks per stage |
| trailer 16:9, episode, clips, shorts 9:16, carousels | five playbooks | complete | none |
| 9:16 trailer ("ratios" pass) | one paragraph in shorts-9x16 and one stage in the process | thin | added [trailer-9x16](../playbooks/trailer-9x16.md) |
| production process pre / production / post | roles, calendar, gates only (post-production); no pre-production or recording-day guidance | gap | added section 3b "Phase map" to [production-process](../playbooks/production-process.md) |
| editing process | [editing-process](../playbooks/editing-process.md) | complete; lacked cut-hygiene habits | added section 13 (word-boundary padding, re-transcribe diff, off-camera level match) |
| scripting and quote harvesting | [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), `tools/harvest_quotes.py` | complete | none |
| zoom-ins and punch-ins | [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md) | complete | none |
| colour grading | [colour-grading](../playbooks/colour-grading.md) | complete | none |
| sound design and sound style, music selection, SFX, loudness | [sound-design-and-style](../playbooks/sound-design-and-style.md) | complete | added a mix-hygiene line |
| B-roll | chapter 09 and a skill, no playbook | gap | added [broll-and-archive](../playbooks/broll-and-archive.md) |
| caption styling | chapter 07 and a skill, no playbook | gap | added [captions-and-typography](../playbooks/captions-and-typography.md) |
| design components | design system, skill and registry, no playbook | gap | added [graphics-and-components](../playbooks/graphics-and-components.md) |
| packaging and thumbnails | [thumbnails](../playbooks/thumbnails.md) | complete | none |
| export specs per product and platform | chapter 15 and a skill, no playbook; no per-product table | gap | added [export-and-delivery](../playbooks/export-and-delivery.md) |
| QA | chapter 16, a skill, agents; no playbook | gap | added [qa-and-review](../playbooks/qa-and-review.md) |

Judgement: a newcomer can follow every topic from a playbook now; each playbook states inputs, ordered steps with rule ids and tiers, checks, common mistakes and evidence limits, and links to the chapter, ledger, skill and agent behind it. Where nothing is measured (vertical trailer, platform specs other than YouTube copies, carousels, codec and bitrate) the playbook says so and labels the content tier C.

## 4. Cross-links

Checked with a script: every hub (root README, docs/00, skills/README, playbooks/README, agents/README, process/AGENTIC-PROCESS.md) links to every other hub and to every playbook (19), skill (17) and agent (17). Before the audit the hubs linked to directories, not to each other; agents/README linked to none of the other hubs, and `examples/`, `research/README.md`, `fonts/README.md` and `process/examples/COVERAGE.md` had no inbound link. Fix: a generated "Navigation" block (between `nav:start` and `nav:end` markers) at the end of each hub; the playbook index, job map and newcomer path now list the new playbooks; the skills index points its playbook column at them; each process stage points to its playbook. Re-run: no orphan Markdown file outside `components/`.

## 5. Checks run after editing

`python3 qa/leak_scan.py` on every touched folder: 0 hits. `python3 qa/check_repo.py`: only component problems remain (README or schema files still being written for new components, and a transient preview wrapper file under `components/`), outside this audit's scope.

## 6. Left open

1. The private "worked example" lessons (single-camera crop cuts, padding, level matching) are carried only as tier C habits; no measured evidence supports them.
2. `R-THUMB-nn`-style finding ids in the packaging rows' evidence column are undefined in the ledgers (as in the source).
3. docs/15 step 2 says the 2024-26 uploads are offered at "1440p and 2160p" while R-ING-02 says "2160p"; R-DEL-01 mentions both. Reconciled later (see "Fixes after cold-read", row 15).
4. The thumbnail and carousel-slide components, and several transition components, are still being completed by another agent; [graphics-and-components](../playbooks/graphics-and-components.md) links to the transition components' folders, and the registry is named as the source of truth. Re-check the table once components are final.
5. Real people's first names appear in R-ROL-02 (team members of the trailer line) and the insider is named in docs/18 as shown on screen in a public video; they are public information but personal names in a public repo may merit a decision by the maintainer.
6. No vertical-trailer, Instagram or TikTok spec exists in any source; the new playbooks say so.

## Fixes after cold-read

Source: `research/coldread-trailer-episode.md` (questions 3, 6, 19, 21, 25, 30; problems 7-9, 11-14, 17, 19-22) and `research/coldread-skills-shorts.md` (problems 6, 7, 10, 15, 23). Files changed: `docs/00`, `01`, `05`, `06`, `07`, `10`, `15`, `16`, `18`, `reference/captions-and-type.md`, `reference/sound-and-music.md`, `reference/format-and-workflow.md`, `reference/story-and-packaging.md`, `LICENSE`, `CONTRIBUTING.md`, new `components/README.md`; `reference/rules.json` and `reference/RULE-INDEX.md` regenerated with `tools/build_rule_index.py` (467 rules, unchanged ids).

| # | finding | fix |
|---|---|---|
| 1 | Q3: why the guest-naming time depends on hook type | `docs/05` step 10 now has a "Why the time depends on the hook type" bullet. It separates what is measured (A: the times, R-TRL-08, R-TRL-17, R-TRL-18, R-TRL-24), the reader inference (C) and the insider's reasoning (B, single witness, R-TRL-12, R-TRL-23). `docs/00` quick-path row points to it |
| 2 | Q6: "one red per episode" read as one red word | `docs/07` step 3 and checklist, `docs/16` checklist and the ledger text of R-CAP-25 now say one red shade (one colour token) for the whole episode, with the 1-2 red words per stack limit kept separate (R-CAP-26). Rule numbers unchanged |
| 3 | Q19: punch-in frequency | `docs/06` step 13 states what is measured (one 0.68 s punch-in in eight openings, none in the body, plus the insider remark) and a new "Punch-in decision table" gives when, how long, how far and how often, with the craft-default starting range (0-3 per 100 s, 20 s apart, 115-125% crop) labelled C |
| 4 | Q21: SFX and music levels | `docs/10` new subsection "SFX and music levels" separates the ledger's "-5 or -10 dB gain on import, sign unverified" from "-5 to -10 dB under the dialogue", lists what is known and unknown, and gives a labelled craft-default mix table (dialogue, music bed, hit, SFX, boom, riser, closing bed). R-SND-34 and the ledger decision table reworded to match |
| 5 | Q25 and shot-rate: no failure path | `docs/16` new section "When a QA check fails" (every hard and soft check: meaning, look first, change, stage) with a shot-rate procedure including the `--thr 0.06` detector note; `docs/06` new "When the pace check fails" paragraph. Step 1 of `docs/16` now says `--thr 0.06` is for one-camera crop cuts only, and documents the exit codes and `--no-fail-exit` |
| 6 | Q30 / P23: licence scope | `LICENSE` rewritten with an explicit path table (MIT: tools, qa, components, examples, process scripts, schemas and examples, design tokens and reference page; CC BY 4.0: docs, reference including rules.json, playbooks, skills, agents, process/AGENTIC-PROCESS.md, design/DESIGN.md, research, root `*.md`), an attribution line, and the copyright-holder placeholder kept. `docs/00` has a new "What you can reuse" section |
| 7 | Report 1 problems 11-12: three numbers called "the number"; three near-silence definitions | `docs/00` new table "Targets, measured ranges and QA fail bands" (length, shots per 10 s, median shot, loudness, true peak, black, near silence) with a "why the band differs" column read against `qa/doac_qa.py` and `qa/trailer_calibration.json`; "Near silence, defined once" (0.2-2.7 s at the pivot, 0.8-2.7 s before a hit, script tests a 0.25 s window below -40 dBFS); `docs/05` step 25.2, `docs/10`, `docs/16`, glossary made consistent |
| 8 | Report 1 problem 13: peak | `docs/00` "Peak, true peak and sample peak": ledger target -0.5 dBTP, craft ceiling -1 dBTP, the script reads true peak when ffmpeg prints one and records `peak_kind`; says to re-measure the delivered file when the report says sample peak |
| 9 | Report 2 problem 6: the 2024 look | `docs/01` new "The three looks" table (2022 legacy, 2024 transitional, 2025-26 current) with lengths, differences and the matching `doac_qa.py` mode; the measured 2024 file (89.0 s) fails only the length check in `current` mode, which is stated as expected. `docs/00`, `docs/05`, `docs/16`, `docs/18` point to it |
| 10 | Report 2 problem 7: shorter sources | `docs/05` new section "Trailers for shorter interviews": R-FMT-03 arithmetic for 20 and 30 minutes, R-TRL-04, evidence base (79.5-126.3 min), a tier C plan (45-90 s, one hook, one loop, what to skip), QA expectation. `docs/01` and `docs/16` link to it |
| 11 | Report 1 problems 7-9: stale references | `docs/00` now points rule ids to `reference/RULE-INDEX.md` and gives the work order as steps 26-32 (ending) and 33-36 (lock); `docs/16` describes `qa/check_design.py`, `qa/coverage.py` and `qa/check_repo.py` instead of "will exist"; the scan for "will exist", "planned", "TODO", "TBD", "not yet" found one more (R-PKG-22 "not yet written"), reworded |
| 12 | Report 1 problem 20: component lines | `docs/07` (4) and `docs/08` (13) "Component: ../components/x/" lines are now links to each folder's README; new `components/README.md` (how components work, anatomy, render, add one, tier labels, all 28 grouped and linked) |
| 13 | Report 1 problem 22: evidence labels | `docs/10`, `reference/sound-and-music.md` and `docs/00` say "A, inferred from levels, not heard" for sound events (basis of R-SND-11, 13, 15 set to "Measured (audio inferred)"); font tables in `docs/07` and the ledger say the tier is for the class, no family is known; `docs/00` has small-sample caveats for frame 1 (6 of 8, 7 of 8) and shot rates |
| 14 | Report 1 problem 10 / report 2 P10: CONTRIBUTING | `CONTRIBUTING.md` rewritten: ledger file per prefix (all 17 prefixes), how to take the next id, row format, tier rules, run `tools/build_rule_index.py` then `qa/check_repo.py`; changes are logged in `CHANGELOG.md` (the file now exists) |
| 15 | `docs/15` "1440p and 2160p" vs R-ING-02 | read against R-DEL-01 (both renditions listed) and R-ING-02 (top rendition 2160p): they agree. `docs/15` step 2, R-ING-02 and its note now say so |

Not changed (outside these files, or a decision for the maintainer): the `doac_qa.py` thresholds and labels; `README.md` wording (`--thr 0.06` in the quick start), `skills/`, `playbooks/`, `agents/` and `process/` wording that repeats the old near-silence, red or peak phrasing (they sit in another agent's files; they should link to the new anchors); the licence scope table is a proposal for the repository maintainer to confirm, as is the copyright holder name; `qa/leak_scan.py` still reports three hits outside these files (a home-folder install path in `README.md`, `skills/README.md` and the cold-read report `research/coldread-skills-shorts.md`).

## Fixes after cold-read (skills/playbooks)

Source: `research/coldread-trailer-episode.md` and `research/coldread-skills-shorts.md`. Scope: `skills/**`, `playbooks/*.md`, `agents/*.md`, `README.md`, `process/validate.py`, `process/AGENTIC-PROCESS.md`, `process/schemas/*`, `process/examples/*`. One new helper script was added in `tools/` (item 7, allowed by the brief). Checks after the edits: `python3 process/validate.py` (11 pairs, PASS, every self-test ok), `python3 qa/leak_scan.py` (0 hits), `python3 qa/check_repo.py` (0 problems).

| # | finding | fix |
|---|---|---|
| 1 | install, prerequisites, clone placeholder, no first test | `README.md` Quick start has a prerequisites table, the `DOAC_PLAYBOOK` variable, an explanation of the clone placeholder, and an ffmpeg synthetic test-clip one-liner (the commands were run). `skills/README.md` and `agents/README.md`: `mkdir -p`, copy only `doac-*` folders and only the agent files (never the two README files), and a "Where the scripts are" paragraph (start from the repository root, or call scripts through `$DOAC_PLAYBOOK`). Every skill that cites a repository script now has a "Tools" section in that form. |
| 2 | `words.json` against `words.raw.json` | Standardised: `tools/transcript_tools.py` writes `words.raw.json`, `process/words_convert.py` turns it into the process-schema `words.json`, and `tools/harvest_quotes.py` reads either. Changed: `skills/doac-story-harvest`, `skills/doac-ingest-and-prep` (unchanged text already correct, Tools added), `playbooks/script-and-quote-harvesting.md` (tools table now has the converter row), `playbooks/trailer-16x9.md`, `playbooks/captions-and-typography.md`, `agents/story-editor.md`, `process/AGENTIC-PROCESS.md` (stage 1 and 2). `tools/sample/words.sample.json` is named as the no-footage test input. |
| 3 | graphics skill and playbook cover 16 of 28, claim of missing components | `skills/doac-graphics-components` has all 28 components grouped from `components/registry.json` and an effect -> component -> rule ids table (flash cuts, split screens, glitch rewind, light leaks, strobe, archive windows, neon icons, mosaic). The "flash-cut and split-screen-seam missing" claim is gone. `playbooks/graphics-and-components.md` states 28 in the registry, adds the same effect table in Step 2, and the carousel and thumbnail components. |
| 4 | carousels: only 16:9 components named, disagreeing slide counts and margins, no example | `skills/doac-carousels` and `playbooks/carousels.md` use the four `carousel-*` components with tested 1080x1350 render commands. Slide count: 5-10 total = cover + 3-8 body + closer (matches the component warning band 3-10). Margins: sides 8% target and 6% hard floor, top 0.07, bottom 0.12 on 4:5; story set 0.12 and 0.22. Tier C label kept. New worked example "From a quote to a 6-slide carousel" with six props files, `overlays.json` (frame [1080,1350], format "9:16") that gives 0 FAIL and 0 WARN under `check_design.py --strict`, and `contact-sheet.png` in `process/examples/carousel-quote-to-6/`. The one-red question is explained (cover box red against caption red). |
| 5 | shorts: no method to turn an episode into three shorts; no variants schema | `playbooks/shorts-9x16.md` and `skills/doac-shorts-9x16` have a ten-step "three shorts from a long episode" method with an evidence label on every step (what is B, what is craft default): count, `harvest_quotes.py`, three shapes, length band 60-90 s (floor 45, ceiling 95; craft default; measured System 1 is 92.1 s), ranges by word id, hook, 9:16 reframe arithmetic plus tested ffmpeg crop commands, captions, ending (with a fallback when no host question follows), validation. New `process/schemas/variants.json` and `process/examples/variants.json`, registered in `validate.py` (11 pairs); project mode checks every `variants/short-*.json`, `clip-*.json`, `carousel-*.json`, `vertical-trailer.json`. Also fixed: the short loudness numbers were cited as R-SND-41 (that is the Clips rule); they now point to the short rows of `reference/sound-and-music.md`. The "1080 px frame" wording now says 1080 px high on the 608x1080 file. |
| 6 | no end-to-end run for a 25-minute interview | New section in `skills/doac-orchestrator/SKILL.md` and `playbooks/production-process.md` (4b): default package, stages, artefacts, who decides, gates, expected working times (labelled craft default, not measured), linking `docs/05-cold-open-trailer.md#trailers-for-shorter-interviews`. Trailer skill and playbook point to the same section. G2 stage numbers (6-8) and the G5 stage (14-15) made consistent between the orchestrator and `process/AGENTIC-PROCESS.md`. |
| 7 | `captions.json` format and `caption_clear.py` overlap rule undocumented | `playbooks/captions-and-typography.md` Step 9 and `skills/doac-captions-typography` document the format, the overlap rule (any overlap of a face grown 15% fails; every 5th frame; frontal detector only, misses turned faces; needs OpenCV). New `tools/overlays_to_captions.py` makes `captions.json` from an overlay plan; run on `process/examples/overlays.json` it wrote `process/examples/captions.json` (18 boxes). `tools/caption_clear.py` itself was not run here (OpenCV is not installed in this environment). |
| 8 | where to view the design reference | `README.md`, `skills/doac-graphics-components`, `skills/doac-qa` and `playbooks/qa-and-review.md`: open `design/design-reference.html` in a browser, rebuild with `tools/build_design_reference.py`, no script reads the page. |
| 9 | `validate.py <project>` wording | Orchestrator, production-process, qa-and-review, `process/AGENTIC-PROCESS.md`: an artefact whose stage has not run is SKIPPED (exit 0), an invalid artefact fails, `--require-all` turns a missing one into a failure (before G5). `validate.py` rewritten to match, with self-tests; exit 2 on a missing folder. |
| 10 | "no Sponsored label" with no legal caveat | `playbooks/episode-16x9.md`, `skills/doac-episode-body`, `skills/doac-packaging`, `playbooks/thumbnails.md`: Craft default note that local advertising-disclosure law and platform rules override the measured episode and every sponsor is disclosed wherever required. |
| 11 | `qa/check_repo.py` refreshes `components/registry.json` | Stated in `README.md`, `skills/doac-orchestrator`, `skills/doac-qa`, `skills/doac-graphics-components`, `playbooks/qa-and-review.md`, `playbooks/graphics-and-components.md`. No qa script was changed. |
| 12 | no entry point by goal | `README.md` "Start here by goal" table (trailer, episode, clips, shorts, carousel, thumbnail, sound, colour, QA, new component), each row linking skill, playbook and chapter. |

Also fixed: the leak scanner flagged a path of the form home-folder/.claude in `README.md`, `skills/README.md` and `research/coldread-skills-shorts.md`; reworded to "the `skills` folder inside the `.claude` folder of your home directory".

Not done, or a judgement call: (a) the schema file is `process/schemas/variants.json`, not `variants.schema.json`, to match the other schemas in the folder; (b) the working-time column in the 25-minute run is a planning estimate, not evidence; (c) the 4:5 carousel check relies on the plan frame [1080,1350] plus `format "9:16"` because `check_design.py` has no `4:5` format value; (d) `contact-sheet.png` is a shipped rendering of placeholder slides, no real person or logo; (e) running `tools/build_design_reference.py --help` regenerated `design/design-reference.html` (the script ignores `--help`); content unchanged except for its timestamp; (f) the optional extras (a 23.976 or 29.97 note, a read-only column in the agents table) were not added because no source supports a rule for them.

## Consistency pass

Scope: `skills/*/SKILL.md`, `playbooks/*.md`, `agents/*.md`, `process/AGENTIC-PROCESS.md`, `README.md` (plus the era text in `process/schemas/brief.json`), made consistent with the statements now canonical in `docs/00`, `docs/01`, `docs/05`, `docs/06`, `docs/07`, `docs/10`, `docs/16` and `reference/`. Wording was changed or linked to the canonical heading; no rule, number or tier was removed. Counts: 15 kinds of inconsistency, about 70 instances in about 37 files, all fixed.

| # | inconsistency found | what changed |
|---|---|---|
| 1 | "true peak" quoted in dBFS (5 files) | dBTP, with a note that `doac_qa.py` records `peak_kind` and a sample peak means re-measuring the delivered file; links to [00 "Peak, true peak and sample peak"](../docs/00-start-here.md#peak-true-peak-and-sample-peak). |
| 2 | red: "one red", "a red word per episode", "reds" (skills, playbooks, agents, process) | one red shade per episode, at most 1-2 red words per stack (R-CAP-25, R-CAP-26); "one per slide" kept only where it is labelled a stricter slide default. |
| 3 | SFX "-5 to -10 dB" stated as a level (4 files) | split into the R-SND-34 gain change on the imported clip versus a level under the dialogue; link to the tier C starting mix in [10](../docs/10-sound.md#sfx-and-music-levels-what-is-known-what-is-not-and-a-starting-mix); audio findings called inferred from levels, not heard. |
| 4 | no handling of the 2024 transitional look (QA skill and playbook, trailer playbook and skill, export playbook, qa-gate, process doc) | each now names the three looks, the `--mode current\|legacy` to run, and that the one 2024 clip (89.0 s) fails the expected-length check in `current` mode; link to [01](../docs/01-format-overview.md#the-three-looks). |
| 5 | host-message length given as one range (4 files) | caveat added: 11-27 s in four of five, the 44 s message is the one measured end to end (R-TRL-59, R-EPI-01). |
| 6 | frame-1 claim stated without "6 of 8" (3 files) | count restored. |
| 7 | punch-in frequency and scale defaults differing (3 files) | aligned to the decision table in [06](../docs/06-cutting-grammar.md). |
| 8 | near silence defined differently (8 files) | each links to [00 "Near silence, defined once"](../docs/00-start-here.md#near-silence-defined-once) instead of re-explaining (0.2-2.7 s at the pivot, 0.8-2.7 s before a hit, the script's 0.25 s window below -40 dBFS). |
| 9 | -23.5 versus -24.9 LUFS for the quiet trailer (3 files) | -24.9 (Tomlinson, trailer window) and the 9 LU gap stated alike; listed as a known false alarm of the loudness check (R-QA-20). |
| 10 | agent outputs not matching `process/schemas` (carousel-designer, shorts-adapter, cut-planner) | field and file names aligned to `variants.json` and `cut-plan.json`. |
| 11 | `harvest.md` / `harvest.json` mismatch between story-editor, skill and process | `harvest.md` is the artefact; `harvest.json` only when the script ranked windows. |
| 12 | evidence-auditor placed at the wrong stage | moved to the stage the process doc uses (before G2, G4, G5, with the completeness-auditor). |
| 13 | role table gaps in `process/AGENTIC-PROCESS.md` and `agents/README.md` | missing roles, outputs and gates added. |
| 14 | broken anchor (`playbooks/carousels.md` -> `../README.md#install`) | now `#quick-start`. |
| 15 | seven skills over the word limit after the additions | trimmed to 1255-1290 words by moving detail into the playbooks (25-minute table to `production-process.md` 4b, caption face-check detail to the captions playbook step 9) and removing repeats; no rule dropped. |

Also: the QA skill, the QA playbook, `qa-gate` and the export playbook now point to [16 "When a QA check fails"](../docs/16-qa-checklist.md#when-a-qa-check-fails); `playbooks/trailer-9x16.md` links the near-silence definition; no "will exist", "planned" or "TODO" text was found in scope.

Checked: every `skills/*/SKILL.md` has `name` and `description` front matter and resolving links and anchors (script run); README "Start here by goal" links all resolve; `qa/leak_scan.py` on the touched files 0 hits; `qa/check_repo.py` 133 markdown files, 0 problems (it also rewrote `components/registry.json`, as designed); `process/validate.py` 11 schema/example pairs, PASS.

Left open: (a) seven skills sit 0.4-3.2% over the ~1250-word target (qa 1255, trailer 1258, graphics 1274, carousels 1285, shorts 1281, captions 1283, orchestrator 1290); going lower would mean deleting rules rather than moving them; (b) `doac_qa.py` still prints the peak under ffmpeg's "dBFS" label (script not editable here); the docs and skills explain it through `peak_kind`; (c) the clip peaks "-0.3 and -1.0" in `playbooks/clips-16x9.md` copy `docs/13`, which does not say whether they are true or sample peaks; (d) the "about 2 s of near silence (-70 to -80 dB)" at the episode end is a different context from the trailer pivot and was left unlinked on purpose.
