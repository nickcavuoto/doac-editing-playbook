---
name: doac-qa
description: "Quality gate for a DOAC-style edit: run the machine checks and the review checklists. Use when the user says: QA this, check the trailer, is it ready to ship, run the checks, review the cut, measure the video, coverage check, design check, go or no go, final review, independent review, did we miss anything. Runs qa/doac_qa.py, qa/check_design.py, qa/coverage.py and tools/measure.py, treats a FAIL as a prompt to look, and works the consolidated checklist by rule id and tier."
title: "Skill: doac-qa (machine checks, review passes, fix loop, G4)"
summary: "Run the four QA scripts on the right inputs, read their output correctly, have two independent reviewers work the checklist by rule id and tier, require a human listen pass, run the fix loop, and write qa-report.json with a go, conditional or no-go verdict for gate G4."
status: "working draft, unofficial independent study"
evidence tier mix: "The script thresholds are calibrated on eight measured trailers (A for the bands, with known false alarms listed). The consolidated checklist mixes A, B and C per line as marked. The review process, verdicts and two-reviewer rule are craft defaults (C). Scripts read levels and pixels; they cannot hear or judge a story."
---

# doac-qa

Unofficial independent study. Distils chapter [16 QA checklist](../../docs/16-qa-checklist.md) and the QA parts of [production-process](../../playbooks/production-process.md). Agent roles: qa-gate (`qa-report.json` machine part), two independent-reviewer runs, completeness-auditor, leak-and-licence-auditor, evidence-auditor (stages 10-12). A FAIL is a prompt to look, never a verdict (R-QA-20). Next: [doac-export-delivery](../doac-export-delivery/SKILL.md). Playbook: [qa-and-review](../../playbooks/qa-and-review.md).

## Inputs

The render, the plans (`cut-plan.json`, `overlays.json`, `sound-plan.json`, `broll-plan.json`, `colour-notes.md`), `story-plan.json`, `brief.json`. Needs ffmpeg and ffprobe; Pillow for `tools/measure.py`; opencv-python for `tools/caption_clear.py`.

## Which script on which input

| script | run on | command |
|---|---|---|
| `qa/doac_qa.py` | a trailer export only: picture end plus the last black, no host message | `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json` |
| `qa/check_design.py` | `overlays.json` (formats 16:9, 9:16, news) | `python3 qa/check_design.py overlays.json --strict` (also `--out report`, `--self-test`) |
| `qa/coverage.py` | the project folder | `python3 qa/coverage.py init <project>`, then `check <project>`, `stamp <project>` after a plan is final |
| `tools/measure.py` | any video: shot sheets, black, silence, loudness | `python3 tools/measure.py <workdir> clip.mp4 0.06` |
| `tools/caption_clear.py` | a render plus caption boxes | `python3 tools/caption_clear.py video.mp4 captions.json` |
| `process/validate.py` | the project folder | `python3 process/validate.py <project>` |
| `process/cutstats.py` | `cut-plan.json` | `python3 process/cutstats.py <project>` |

## Steps

1. **Machine QA (stage 10).** Use `--mode current` for the 2025-26 look and for the 2024 look (the one measured 2024 file, 89.0 s, fails only the length check there; write the one-line reason "2024 look, about 90 s, R-TRL-03"), and `--mode legacy` for a deliberate 2022 look; the three looks and the mode that fits each are in [01](../../docs/01-format-overview.md#the-three-looks). The bands are alarms set around eight openings, not targets: [targets, measured ranges and QA fail bands](../../docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands). Set `--thr 0.06` for a one-camera edit whose angle changes are crops; at the default 0.30 a trailer with 82 real cuts registered 3. Do not run `doac_qa.py` on an episode body, a clip or a short: it is calibrated on trailers and measures the trailer window.
2. **Read the output.** Hard checks in current mode: picture length 95-140 s (R-TRL-01); median shot 0.8-1.4 s and 5.5-9.5 shots per 10 s (R-CUT-01); ends on black for at least 1.4 s, 3-5 s preferred (R-TRL-54); -19.5 to -13.0 LUFS; true peak at or below -0.5 dBTP (the script prints ffmpeg's dBFS label; its report says in `peak_kind` whether it read a true or a sample peak, and a sample peak must be re-measured as true peak on the delivered file, see [peak, true peak and sample peak](../../docs/00-start-here.md#peak-true-peak-and-sample-peak)); first frame not black (R-TRL-05). Soft checks (warn only): last 30 s slower (R-TRL-40); frame rate 24, 25 or 30; audio in the first 0.5 s; boom at or above -20 dBFS (R-TRL-53); decay below -40 dBFS within 4 s; a near-silent beat before the end (any 0.25 s window below -40 dBFS; the script does not test the length or the place; R-SND-07 gives 0.2-2.7 s at the name pivot, R-TRL-39 0.8-2.7 s before a hit or section change; [near silence, defined once](../../docs/00-start-here.md#near-silence-defined-once)). Legacy mode swaps in length 55-62 s (R-TRL-02), median shot 0.9-2.0 s and black of at least 1.2 s (R-TRL-60).
3. **Treat a FAIL as a prompt to look.** Open the frame or waveform at the flagged time, decide, and write a one-line reason (R-QA-02). What to change, and in which stage, for each failed check: [when a QA check fails](../../docs/16-qa-checklist.md#when-a-qa-check-fails). Known false alarms (R-QA-20 [A]): Zelenskyy runs 2.61 shots per 10 s (raw detector; about 5.4 corrected) and fails pace; Pearlman has no boom and Zelenskyy's black fades to silence, so both can warn on the boom checks; Tomlinson (-24.9 LUFS on the trailer window) is about 9 LU quieter than the other seven and fails loudness; Pearlman fails the last-30-s check; scene-filter counts under-count dissolves and flashes; cropdetect gives false letterbox widths on dark sets.
4. **Design and coverage.** `check_design.py --strict` has 0 FAIL; `coverage.py check` exits 0 (every registered component, shot and sound, colour, packaging and variant row decided USE or SKIP with code a-e and a reason; SKIP codes: a nothing in the story calls for it, b it would cover the face, c it collides with a stronger item, d not built or not verified, e tier C and no opt-in). The completeness-auditor runs before G2, G4 and G5. To compare a frame by eye, open [`design/design-reference.html`](../../design/design-reference.html) in a browser (rebuild: `python3 tools/build_design_reference.py`); no script reads it. `qa/check_repo.py` is for editing this repository and rewrites `components/registry.json`.
5. **Review passes (stage 11).** Two independent reviewers read the cut against the checklist without seeing the author's reasoning and report by rule id and tier. A person does the **listen pass**: music with dialogue off, sound design alone, then all three. The scripts never hear.
6. **Work the consolidated checklist** (chapter 16), tick each box or write a one-line reason. Six items the insider named: hook, respect the audience, respect the guest, moment of value, justification, first principles (nine of fifteen are unknown) [B].
   - Story: whole transcript read [B] (R-STO-01); no AI picked the hook (R-STO-02); Jenny test (R-STO-03); the story hat decides (R-STO-17); hook, title and thumbnail make one promise [C] (R-TRL-68); no line changes meaning, splices covered (R-QA-09, R-TRL-62, R-TRL-63); vulnerable moments held [A] (R-QA-10, R-QA-11).
   - Structure: guest in the chair in frame 1 [A] (R-TRL-05, R-TRL-06); hook words on screen from the first second (R-TRL-09); name ident at 11-24 s after a claim hook, 36-41 s after a value or demo hook (R-TRL-17, R-TRL-18, R-TRL-24); one value moment with at least one item withheld (R-TRL-26, R-TRL-28); low point 34-84% (R-TRL-35, R-TRL-36); two or more unpaid promises, last loop biggest (R-TRL-48, R-TRL-49, R-TRL-58); length 1:40-2:15 current or 57-60 s plus bumper legacy, counted to the last picture frame (R-TRL-01, R-TRL-02); last 30 s slower (R-TRL-40).
7. **Fix loop (stage 12).** The reviewer files a finding; the file's writer fixes it; re-run the machine QA. Severity: BLOCKER, MAJOR, MINOR; every BLOCKER and MAJOR closed or waived by the director in writing.
8. **Verdict and G4.** `qa-report.json` (schema `process/schemas/qa-report.json`) verdict go, conditional or no-go. The 100% test: an idea is in only if it is right in that moment, "99% is not in" [B] (R-QA-03); never release a trailer you are not happy with (R-QA-04). Do not show the trailer to the guest before release (R-QA-22). After release read the retention curve first, then comments, and change what repeats (R-QA-08).

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" trailer.mp4 --mode current --thr 0.06 --out report.json   # trailers only; --thr 0.06 for a one-camera edit, default 0.30 for multi-camera
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
python3 "$DOAC_PLAYBOOK/qa/coverage.py" check project/
python3 "$DOAC_PLAYBOOK/process/validate.py" project/ --require-all
python3 "$DOAC_PLAYBOOK/process/cutstats.py" project/
python3 "$DOAC_PLAYBOOK/tools/overlays_to_captions.py" overlays.json -o captions.json && python3 "$DOAC_PLAYBOOK/tools/caption_clear.py" video.mp4 captions.json --every 5   # needs opencv-python
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir clip.mp4 0.06
```

## Outputs

`qa-report.json` with machine results, two review sets of findings, waivers, the listen-pass note and the verdict; `COVERAGE.md`.

## Common mistakes

- Running `doac_qa.py` on a clip, short or episode body.
- Leaving `--thr` at 0.30 for a crop-based cut.
- Treating a script FAIL as a verdict, or a PASS as "sounds good".
- Letting the author review their own work; a single reviewer.
- Using outside rebuild numbers (statement counts, 30% and 80% interrupts) as checks (R-QA-18).
- Skipping the human listen pass.

## Evidence limits

Eight openings calibrate the bands; none from 2023. Audio checks read levels only (inferred, not heard). No script covers the episode body, clips or shorts; use the numbers in their skills and `tools/measure.py`.
