---
title: Worked examples
summary: Where to find every worked example in the repository (a fictional episode carried through all pipeline files, a fictional run ledger and coverage table, one preview per component, and the measured-opening tables) and how to run them.
status: index; every example is fictional or a measurement table, nothing is DOAC material
evidence tier mix: "Fixtures are craft defaults (C) that follow the A and B rules they cite; the measured-opening tables are A (calibration data from eight openings)."
---

# Worked examples

> Unofficial independent study. No DOAC frame, clip, audio, thumbnail or transcript is included. The example guest "Dana Whitfield" and the episode "why rest is a skill" are invented so that every file can be read and validated without any real person's content.

This folder is an index; the examples themselves live next to the thing they exemplify so that the validators can reach them.

## 1. One fictional episode through the whole pipeline

[`../process/examples/`](../process/examples/) holds one project, file by file, in the order the pipeline produces them. Each validates against its schema in [`../process/schemas/`](../process/schemas/).

| step | file | what it shows | read with |
|---|---|---|---|
| 0 brief | [`brief.json`](../process/examples/brief.json) | era, fps, master and vertical size, palette mode, approver, tier C opt-ins, AI policy | [production-process](../playbooks/production-process.md) |
| 1 ingest | [`words.json`](../process/examples/words.json) | word-level transcript with speakers and times | [doac-ingest-and-prep](../skills/doac-ingest-and-prep/SKILL.md) |
| 2-3 story | [`story-plan.json`](../process/examples/story-plan.json) | three hooks with the Jenny test, value moment and withheld item, low point and lift, final loop | [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md) |
| 4 dialogue | [`cut-plan.json`](../process/examples/cut-plan.json) | shots with source ranges, angles, reasons and rule ids | [editing-process](../playbooks/editing-process.md) |
| 5 B-roll | [`broll-plan.json`](../process/examples/broll-plan.json) | every shot tied to a spoken word, source and rights note | [broll-and-archive](../playbooks/broll-and-archive.md) |
| 6 text and graphics | [`overlays.json`](../process/examples/overlays.json) | captions and graphics as components with props and times | [captions-and-typography](../playbooks/captions-and-typography.md), [graphics-and-components](../playbooks/graphics-and-components.md) |
| 7 sound | [`sound-plan.json`](../process/examples/sound-plan.json) | music, near silence, hit, boom, voice chain and loudness targets | [sound-design-and-style](../playbooks/sound-design-and-style.md) |
| 8 colour | [`colour-notes.md`](../process/examples/colour-notes.md) | a report-before-you-change colour note | [colour-grading](../playbooks/colour-grading.md) |
| coverage gate | [`coverage_decisions.json`](../process/examples/coverage_decisions.json), [`coverage.json`](../process/examples/coverage.json), [`COVERAGE.md`](../process/examples/COVERAGE.md), [`registry.pinned.json`](../process/examples/registry.pinned.json) | USE and SKIP decisions with reason codes a-e | [production-process](../playbooks/production-process.md) |
| 10-11 QA | [`qa-report.json`](../process/examples/qa-report.json) | machine block, manual rows, findings with severity | [qa-and-review](../playbooks/qa-and-review.md) |
| 13 packaging | [`packaging.md`](../process/examples/packaging.md) | thumbnail, title, description and chapters for the example | [thumbnails](../playbooks/thumbnails.md) |
| the log | [`RUN-LEDGER.md`](../process/examples/RUN-LEDGER.md) | one line per agent run: stage, task, artifact, tier, result | [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md) |

Run them:

```bash
python3 process/validate.py                         # every schema/example pair plus cross-file checks
python3 process/cutstats.py process/examples        # pace, shot mix, host timing, word-onset alignment of the example cut
python3 qa/check_design.py process/examples/overlays.json
python3 qa/coverage.py check process/examples --no-write   # the gate: exits 0 only when every row is decided
```

To start your own project, copy the folder, replace the content and keep the file names; the validator and the gates read those names.

## 2. One preview per component

Each folder under [`../components/`](../components/registry.json) has a `sample.props.json`, a `props.schema.json`, a `check.py` and a rendered `preview.png` on a synthetic plate. Render any of them:

```bash
python3 tools/fetch_fonts.py
python3 components/_lib/render.py word-stack-caption --t 1.5 --out out/caption.png
```

The visual gallery with every component, token and colour is [`../design/design-reference.html`](../design/design-reference.html).

## 3. Measured examples (what the rules were measured from)

| file | what it shows |
|---|---|
| [`../research/measured-openings.md`](../research/measured-openings.md) | per-opening numbers from eight trailer openings: length, shots, captions, ident time, black, loudness |
| [`../qa/trailer_calibration.json`](../qa/trailer_calibration.json) | the same numbers in the form the QA script uses |
| [`../research/frame-index.md`](../research/frame-index.md) | public video id and timestamp of every frame that supports a rule, so you can look the frame up yourself |
| [`../playbooks/recipes.md`](../playbooks/recipes.md) | every named recipe with exact steps and its evidence label |

## 4. Use the examples as templates, not as targets

The fictional episode passes its own checks; that makes it a template for file shape, not a standard of quality. Quality comes from the rules and from your judgement at the gates ([qa-and-review](../playbooks/qa-and-review.md)).

Back to the start: [README](../README.md), [docs/00 Start here](../docs/00-start-here.md).
