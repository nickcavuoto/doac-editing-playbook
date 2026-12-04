---
title: "Playbook: QA and review (machine checks, listening pass, two reviewers, release gate)"
summary: "The order in which to check a finished cut: scripts first, then a sound-off watch pass, a listening pass, two independent reviews against the rule ledger, a fix loop and the release gate; plus the severity scale, the report format and the checks that only a person can make."
status: "working draft, unofficial independent study"
evidence tier mix: "The 15-point checklist, the one-line justification test, 'the 100% test' and the review passes are B (one insider; only six checklist items were named). The trailer metrics are A (calibrated on eight measured openings). The order of operations, severity scale and report format are craft defaults (C) built to enforce those rules."
---

# Playbook: QA and review

> Unofficial independent study. The scripts read levels and frames; they never watch or listen. A FAIL is a prompt to look, not a verdict (R-QA-20). The insider's checklist has 15 items and only six were named; the other nine are unknown and are not invented here.

**What you will make.** A `qa-report.json` (schema [`../process/schemas/qa-report.json`](../process/schemas/qa-report.json), example [`../process/examples/qa-report.json`](../process/examples/qa-report.json)) with machine results, the manual checklist and a list of findings, each with a rule id, tier, severity and owner; then a yes or no at gate G4. Full checklist: [16 QA checklist](../docs/16-qa-checklist.md). Skill: [doac-qa](../skills/doac-qa/SKILL.md). Agents: [qa-gate](../agents/qa-gate.md), [independent-reviewer](../agents/independent-reviewer.md), [evidence-auditor](../agents/evidence-auditor.md), [completeness-auditor](../agents/completeness-auditor.md), [leak-and-licence-auditor](../agents/leak-and-licence-auditor.md).

## The order

1. **Machine checks** (minutes, repeatable).
   - `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json`. Use `--mode legacy` only for a deliberate 2022 look; a 2024-look trailer (about 90 s, one measured clip) runs in `current` mode and fails only the length check, which is expected ([the three looks](../docs/01-format-overview.md#the-three-looks)). Use `--thr 0.06` when angle changes are crops of one camera; at the default 0.30 a one-camera trailer with 82 real cuts registered 3 shots. Feed it the trailer only (picture end plus the last black, no host message).
   - `python3 qa/check_design.py overlays.json` (every overlay against its component schema, the tokens and the component's own checks).
   - `python3 qa/coverage.py check <project>` (every component, shot, sound class, colour step and packaging item has a written USE or SKIP with a reason).
   - `python3 tools/measure.py <workdir> trailer.mp4` for shot sheets, black, loudness and a 0.25 s RMS curve; `python3 tools/caption_clear.py` for caption and face overlap.
   - `python3 qa/check_repo.py` is for this repository, not for your project; it also refreshes `components/registry.json`, so a changed registry afterwards is normal.
   - To compare a frame by eye with the system, open [`../design/design-reference.html`](../design/design-reference.html) in a browser (rebuild: `python3 tools/build_design_reference.py`); no script reads that page.
2. **Read the output.** Hard checks in `current` mode: picture length 95-140 s, median shot 0.8-1.4 s, 5.5-9.5 shots per 10 s, black end of at least 1.4 s (3-5 s preferred), integrated loudness -19.5 to -13.0 LUFS, true peak at or below -0.5 dBTP (the script prints ffmpeg's dBFS label and records `peak_kind`; if it says sample peak, re-measure the delivered file, see [peak, true peak and sample peak](../docs/00-start-here.md#peak-true-peak-and-sample-peak)), first frame not black. These bands are alarms set around eight openings, not targets ([why they differ](../docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands)). Soft checks warn only (last 30 s slower, frame rate 24, 25 or 30, audio in the first 0.5 s, boom level and decay, a near-silent beat before the end: any 0.25 s window below -40 dBFS, not a measured length ([near silence, defined once](../docs/00-start-here.md#near-silence-defined-once)); the loudness check reads the trailer picture only, so it differs from the opening-file figures in [sound design](sound-design-and-style.md)). Known false alarms from the calibration: Zelenskyy runs 2.61 shots per 10 s (raw detector; about 5.4 corrected) and fails the pace checks; Pearlman has no boom and Zelenskyy's black fades to silence, so both can warn on the boom checks; Tomlinson (-24.9 LUFS on the trailer window) is about 9 LU quieter than the other seven and fails the loudness check; Pearlman fails the last-30-s check (Greene passes it on the raw mean) ([`../qa/trailer_calibration.json`](../qa/trailer_calibration.json), [`../research/measured-openings.md`](../research/measured-openings.md)). Confirm anything doubtful on frames (R-QA-20).
3. **Watch pass with the sound off** (the cut must read without audio): the guest in frame 1 and speaking, hook words on screen, the ident window, each B-roll shot pictures a word, nothing over the face, the last 30 s slower, a held ending. Work from frames you opened, and say which.
4. **Listening pass** (people, not scripts): music alone against muted dialogue, sound design alone, then all three together, one at a time (R-ROL-03 [B]). Many viewers listen on a run or in a podcast app (R-SND-25). No script has heard the music, hit or boom; their levels are inferred.
5. **Two independent reviews**, each without seeing your reasoning or the other's notes: reviewer A works from frames with the sound off, reviewer B from the transcript and the plan files. They file findings by rule id and tier and never edit.
6. **Fix loop.** The role that writes each artifact fixes it; the editor of record re-renders; re-run steps 1-3 on what changed. One writer per artifact. For each failed machine check, [when a QA check fails](../docs/16-qa-checklist.md#when-a-qa-check-fails) says what to look at, what to change and in which stage; fix the cut, never the number.
7. **Release gate (G4).** Any item that fails and cannot be fixed means the trailer does not ship [B] (R-QA-01, R-QA-03, R-QA-04).

## The checks only a person can make

| check | what to ask | rules |
|---|---|---|
| hook | does it play to the viewer's gut, show who the guest is, what the topic is, and why anyone should care | R-QA-01, R-TRL-05 to R-TRL-09 |
| respect the audience | simplest terms; viewers are not idiots | R-QA-11 |
| respect the guest | no harsher hook than the guest deserves; vulnerability breathes (hold the face, do not shorten the emotion) | R-QA-10, R-QA-11 |
| moment of value | one free piece of wisdom or framework the viewer could keep | R-STO-10 |
| justification | every element explainable in one line, otherwise delete it | R-QA-02, R-TRL-66 |
| first principles | a story, entertainment, engagement, value, a promise | R-STO-10 |
| meaning | no line changes what the guest meant; every splice is covered by a black card, host line, B-roll or caption bridge | R-QA-09, R-TRL-62, R-TRL-63 |
| unpaid promises | two or more loops open; the last is the biggest | R-TRL-48, R-TRL-49 |
| not over-revealing | the intro does not give away the answers, and not every part is a cliffhanger | R-QA-14 |
| one promise | hook, title and thumbnail make the same promise | R-TRL-68 [C], R-PKG-01 |

## Severity and report format [C]

| severity | meaning | action |
|---|---|---|
| BLOCKER | breaks a tier A rule or the guest's meaning, or leaks a private or unlicensed asset | does not ship |
| MAJOR | breaks a tier B rule or a hard machine check without a written reason | fix, or director signs a written exception |
| MINOR | breaks a craft default or a soft check | fix if cheap |
| NOTE | observation, a question for the director | no action needed |

Each finding states: what was seen (one sentence), the rule id, its tier and basis, the method (`frames`, `read` or `measured`; never `listened` for a script), where (time or shot id) and who owns the fix. Findings that rest on a tier C rule are never BLOCKERS unless the director opted in to that rule.

## Rules for the person doing the review

- Justify every element in one line, or delete it (R-QA-02). Admit an idea only when it is 100% right in that moment; "99% is not in" (R-QA-03). Never release a trailer you are not happy with (R-QA-04). Do not let edits be noticed (R-QA-06).
- Test one variable at a time and hold the rest constant (R-QA-07). Set a deadline for each decision (R-QA-16).
- Do not apply outside numeric rules to a DOAC cut: trailer length by episode length, 7-13 bold statements, "questions at most 30%" and pattern interrupts at 30% and 80% are not supported by the eight measured trailers (R-QA-18).
- Never show the trailer to the guest before release (R-QA-22).
- After release: read the retention curve first, then the comments, and change what repeats (R-QA-08).

## Common mistakes

- Treating a script FAIL as a ship decision, or a script PASS as a listen.
- Showing the reviewer your reasoning first.
- Running `legacy` mode on a 2025-26 trailer (it fails on length).
- Judging colour: reviewers report a colour gap with a before and after; they never change the grade (see [colour-grading](colour-grading.md)).
- Skipping the private-link check ([export-and-delivery](export-and-delivery.md)).

## Evidence limits

The trailer script is calibrated on eight measured openings and does not measure the episode body, clips or shorts. The insider's other nine checklist items are unknown. Reviewers cannot hear music from a script.

Related: [production-process](production-process.md), [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md), [trailer-16x9](trailer-16x9.md).
