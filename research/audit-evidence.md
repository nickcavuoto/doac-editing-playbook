---
title: Evidence-consistency audit
summary: Checks run, counts, each contradiction found and how it was fixed, and what is left open
status: audit record; edits already applied to the public files
---

# Evidence-consistency audit

Scope: numbers against measurements, tiers, single-witness wording, rule-id validity, audio wording, and the QA script thresholds against the calibration file. Completeness is covered separately in `research/audit-completeness.md` and is not repeated here. `components/` was not touched.

## Checks run

| check | method | result |
|---|---|---|
| Rule-id validity | every `R-XXX-nn` in every public file compared with `reference/rules.json` (467 rules) | 281 files, 8,266 citations; 57 distinct ids did not exist, all legacy source-note labels in the evidence column of `reference/story-and-packaging.md`; after the fix 0 bad ids; every rule is cited at least once outside the ledger and index |
| Tier tags next to a cited id | `[A]`, `[B]`, `[C]` beside a rule id compared with the ledger tier | 9 mismatches found, plus 2 in generated files; 6 remain, all explained below |
| Numbers against measurements | numeric claims near rule ids compared with `qa/trailer_calibration.json`, `research/measured-openings.md` and the ledger rows | 74 flagged by the script, nearly all false positives (a different window or a different count method); the real contradictions are listed below |
| DOAC-fact claims with no basis | scan for "DOAC does", "always", "never" and similar without a tier or basis | 0 hits |
| Effect claims | scan for views, retention, clicks, revenue, "drives" and "boosts" | no rule is presented as driving any of them; the ledger and docs say no performance data exists |
| Single witness | every mention of the insider, "confirmed", "two sources", "three sources" and "interviews" | docs already say one witness across four interviews; two ledger basis labels were ambiguous and were changed |
| Audio wording | scan for "heard", "sounds", "audible", "listen" | audio is described from levels only; one extra note was added to the README |
| QA script against calibration | each threshold and expect string in `qa/doac_qa.py` against `qa/trailer_calibration.json` | thresholds match; four strings were wrong and were corrected (no logic or threshold changed) |
| Leak scan | `python3 qa/leak_scan.py .` from the repo root | 0 hits in everything outside `components/` (see "Left open") |
| Script syntax | `python3 -m py_compile qa/doac_qa.py` | passes |

## Contradictions found and fixed

### Numbers

| # | where | problem | fix |
|---|---|---|---|
| 1 | playbooks, skills, docs citing the near silence before the name hit | one rule id was cited for two different durations: R-SND-07 gives 0.2-2.7 s at the name pivot, R-TRL-39 gives 0.8-2.7 s before any hit or section change | citations now read "R-SND-07 for 0.2-2.7 s at the name pivot; R-TRL-39 gives 0.8-2.7 s before any hit or section change" in `playbooks/trailer-16x9.md`, `skills/doac-trailer-16x9/SKILL.md`, `playbooks/sound-design-and-style.md`, `skills/doac-sound-design/SKILL.md` |
| 2 | `docs/16-qa-checklist.md`, `playbooks/qa-and-review.md`, `skills/doac-qa/SKILL.md`, `process/AGENTIC-PROCESS.md` | the near-silent soft check said "at least 0.8 s", but the script looks for a 0.25 s window | rewritten to say the script's window is 0.25 s and the ledger range is 0.2-2.7 s (R-SND-07) and 0.8-2.7 s (R-TRL-39) |
| 3 | same four files | known false alarms listed Greene and Pearlman as ending slow or fast in ways the calibration file does not show | replaced with calibration-accurate wording: last-30-s check passes Greene, Hart, Tomlinson, McConaughey, Zelenskyy and fails Pearlman (1.07 vs 1.22 s); the ledger's R-TRL-40 reading of Greene is the analyst's |
| 4 | `docs/05-cold-open-trailer.md` item 19 | "Greene and Pearlman end fast" stated flatly | now says the ledger reads both as ending fast and the script agrees only for Pearlman |
| 5 | `docs/06-cutting-grammar.md` | the 2022 pace line gave 4.1 and 7.3 only | now gives both analyst values (R-CUT-01) and the raw detector values 4.2 and 7.0 |
| 6 | `docs/05-cold-open-trailer.md` | Pearlman boom level contradicted R-SND-13 | corrected to -22 to -35 dBFS across its black (R-SND-13) |
| 7 | `reference/trailer-structure.md` R-TRL-53 conditions | said Pearlman -29 to -39 dBFS | now "-22 to -35 per R-SND-13; an earlier read on another window gave -29 to -39" |
| 8 | `qa/doac_qa.py` strings | loudness expect said "6 of 8" (ledger is 7 of 8); the rule label read "R-SND loudness" (not an id); boom expect and note did not give the measured range | corrected to "7 of 8", "R-SND-37", "measured -11.7 to -22.7, R-SND-09", and the note now says Pearlman and Zelenskyy have none and Tomlinson reads -22.7, so all three can warn; inferred, not heard |
| 9 | `docs/10-sound.md`, `docs/15-export-delivery.md`, `playbooks/export-and-delivery.md`, `README.md` | loudness figures were given without saying which window | each now says the ledger figure (-14.8 to -15.9 LUFS) is the 150 s opening file with the host message and the script reads the trailer picture only (-15.1 to -16.0 LUFS, LRA 4.3-6.2); LRA wording reconciled (R-SND-37 4-8 vs R-SND-38 4-7) |
| 10 | `docs/05-cold-open-trailer.md`, `docs/00-start-here.md`, `docs/14-thumbnails-titles-packaging.md`, `playbooks/thumbnails.md` | host message length given as one number; R-PKG-11 given as 86-98 without the 69-99 range across all eight | host message now 11-27 s in the 2025-26 files and 44 s in one (R-EPI-01); R-PKG-11 now "86-98 (2025-26; 69-99 across all eight)" |

Reconciled, not contradictions: loudness, peak and LRA differ between the trailer-picture window and the 150 s opening file; shot counts differ between the raw scene detector and the analyst-corrected counts. Both pairs are now labelled where they appear.

### Tiers and basis

| # | where | problem | fix |
|---|---|---|---|
| 11 | `docs/04-pre-edit-story-work.md` | R-STO-10 tagged [B], ledger tier A | tag set to [A] |
| 12 | `playbooks/script-and-quote-harvesting.md` | R-TRL-49 and R-TRL-50 shared one [A] tag; R-TRL-50 is [B] | tags split: R-TRL-49 [A], R-TRL-50 [B] |
| 13 | `docs/03-inputs-and-ingest.md` | R-ING-03 tagged [C], ledger tier B | tag corrected |
| 14 | `process/AGENTIC-PROCESS.md` | R-BRL-01 and R-TRL-66 tiers mis-stated | now "(R-BRL-01 tier A, R-TRL-66 tier B)" |
| 15 | `docs/15-export-delivery.md` | R-EPI-16 (tier B) sat next to an [A] tag; shorts loudness cited R-SND-41, which is the Clips rule | [A] now attached to R-DEL-01 and R-EPI-16 marked [B]; shorts loudness cites the short table in the sound ledger (two files, no rule id) |
| 16 | `playbooks/export-and-delivery.md` | vertical short row cited R-SND-41 for shorts loudness | cites R-DEL-07 [B] and the short table |
| 17 | `skills/doac-export-delivery/SKILL.md` | the "no scaling or frame-rate conversion" line carried [C] but cited R-DEL-01 [A] | now "[C] (craft default; R-DEL-01 [A] covers only the single 16:9 file)" |
| 18 | `playbooks/trailer-9x16.md` | step 1 mixed [A]/[B] 16:9 values with their carry-over into 9:16 | evidence note added: carrying the values into 9:16 is [C], an adaptation; no vertical DOAC trailer exists |
| 19 | `docs/05-cold-open-trailer.md` | an insider reason was stated as fact | hedged as the insider's claim |

### Single witness

| # | where | problem | fix |
|---|---|---|---|
| 20 | `reference/trailer-structure.md` R-TRL-51 and `reference/rules.json` | basis "Insider, 3 sources" reads as three confirmations | "Insider (single witness), repeated in interviews" |
| 21 | `reference/sound-and-music.md` R-SND-23 and `reference/rules.json` | basis "Insider, two interviews" | "Insider (single witness), two interviews" |
| 22 | `docs/14-thumbnails-titles-packaging.md`, `playbooks/thumbnails.md` | R-PKG-15 worded as if view data supported it | now "the insider says ... his claim, no view data" |

The docs already count the insider once across four interviews (4xBk, RRgI, DeDV probable, IT2). No other place implied multiple confirmations. No "DOAC does X" claim rests only on an outside rebuild.

### Rule ids

| # | where | problem | fix |
|---|---|---|---|
| 23 | `reference/story-and-packaging.md` evidence columns | 57 legacy labels (R-CHAP, R-CLIP, R-DESC, R-PACK, R-SHORT, R-THUMB, R-TITLE) looked like rule ids and were not in `reference/rules.json` | renamed to "clip measurement" style source-note labels (60 occurrences); one sentence added to the chapter intro saying these are source-note labels, not rule ids |
| 24 | `docs/00-start-here.md`, `docs/05-cold-open-trailer.md` | R-TRL-09 cited for "no captions in 2022"; the rule that says it is R-CAP-01 | citation corrected, R-CAP-01 added |
| 25 | `skills/doac-export-delivery/SKILL.md` | R-DEL-01 cited for a point it does not make | citation corrected (see 17) |

Result after the fixes: 0 ids cited that do not exist.

## Left open

1. "5 of 8" near-silent count (QA expect string): the ledger lists four openings with measured near-silence, so five cannot be confirmed from the ledger. Left as written; the script's own tally is the authority.
2. The "boom decays within 4 s" label in the script compares a level about 4.75 s after the black starts, not 4 s. Label left as is; the check passes the same files either way.
3. `reference/format-and-workflow.md` line 120 still gives the host message as "20-44 s" while R-EPI-01 and the docs say 11-27 s and 44 s. The ledger line was not rewritten because the 20 s figure may come from a different file; check against the measurement notes.
4. R-SND-37 (LRA 4-8) and R-SND-38 (LRA 4-7) differ in the ledger. The docs now explain it; the ledger rows were left alone.
5. `process/examples/COVERAGE.md` tiers (rows at lines 19 and 109) are generated and show B where the cited ids are A. Regenerate with the build tool rather than editing by hand.
6. The R-CUT-01 ledger value (analyst-corrected) differs from the calibration table (raw detector). Both are now shown side by side in `docs/06`; the ledger row was not changed.
7. Shorts loudness has no rule id; it lives in a ledger table. A rule row would make the citation cleaner.
8. `qa/leak_scan.py .` reports one hit in a generated `components/*/preview.png.wrap.html` file (an absolute local path inside an iframe wrapper). The path of the hit changes between runs, so the component builder is still writing these. `components/` was not touched here. The builder needs to strip the path, or delete the wrap files, before release.

## Edits to `qa/doac_qa.py`

String text only: "6 of 8" to "7 of 8", the rule label to "R-SND-37", the last-30-s and boom expect strings, and the boom note. No threshold, comparison or control flow changed. `python3 -m py_compile qa/doac_qa.py` passes.
