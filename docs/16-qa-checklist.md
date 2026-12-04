---
title: "16. QA checklist and common mistakes"
summary: "One consolidated pre-delivery checklist grouped by stage, plus the machine QA script for the trailer export (qa/doac_qa.py), the insider's six known checklist items, and the mistakes that recur across the whole format."
status: "Unofficial independent study. Draft for contributors. The script's thresholds are calibrated on 8 measured openings; it sets no ship threshold and never listens."
evidence tier mix: "Each checklist line carries its own tier (A, B or C) and rule id; the machine thresholds are A (measured on 8 openings); the insider's six items are B (single witness)"
---

# 16. QA checklist and common mistakes

Unofficial, independent study of the Diary of a CEO (DOAC) format. Tiers: A = measured on two or more real DOAC files; B = one file or one insider statement; C = craft default or reader inference. This chapter checks the work of every other chapter: [05 cold-open trailer](05-cold-open-trailer.md), [06 cutting grammar](06-cutting-grammar.md), [07 captions and typography](07-captions-typography.md), [08 graphics](08-graphics.md), [09 B-roll, stills, archive](09-broll-stills-archive.md), [10 sound](10-sound.md), [11 colour and look](11-colour-and-look.md), [12 full episode](12-full-episode.md), [13 clips and shorts](13-clips-and-shorts.md), [14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md), [15 export and delivery](15-export-delivery.md).

## Goal
One consolidated checklist to clear before you deliver, grouped by stage, plus the machine check for the trailer file.

## Time budget
Not stated for QA. Related insider points: set a deadline, because with none a 15-minute decision takes hours [B] (R-QA-16, R-ROL-05); if you are unhappy two hours before release, keep working until it goes out [B] (R-QA-04). Review is the spare half day of the trailer's roughly 2.5-day budget [C].

## Evidence
The checklist items inherit the tier shown. The machine script's thresholds are calibrated on 8 measured openings. The insider's own 15-point checklist is never listed in any source; only six items are known (table in Decision points).

## Inputs
- The trailer export (picture ending at or just after the last black).
- The finished episode, clips and shorts, thumbnail, title and description.
- The QA script `qa/doac_qa.py` and its calibration file `qa/trailer_calibration.json` (both in this repository).
- Overlay plan checks, all in [../qa/](../qa/):
  - `qa/check_design.py overlays.json [--strict] [--out report.json]` checks an overlay plan (`process/schemas/overlays.json`; a worked example is `process/examples/overlays.json`) against the component props schemas, the colour and type tokens in [../design/](../design/) and each component's own `check.py` (payload scale, red count, durations, era and format limits, face clearance). It prints FAIL (fix it) and WARN (read it; `--strict` turns WARN into a failure). `--self-test` checks that every component in [../components/](../components/README.md) ships its schema, sample, preview and check.
  - `qa/coverage.py init|check|stamp <project_dir>` is the coverage gate: every component, shot, sound class, colour step and packaging item gets an explicit USE or SKIP (codes a-e) before anything heavy renders.
  - `qa/check_repo.py` checks this repository itself (front matter, links, rule ids, leaks, component completeness). It rewrites `components/registry.json` as a side effect. Run it before contributing.

## Steps
1. **Run the machine QA on the trailer export.** Command (needs `ffmpeg` and `ffprobe` on the path), run from the repository root:
   `python3 qa/doac_qa.py <video> --mode current|legacy [--thr 0.06] --out report.json`
   Use `--mode current` for the 2025-26 look and for the 2024 look, and `--mode legacy` for a 2022 look (the three looks are defined in [01](01-format-overview.md#the-three-looks)). A 2024-look trailer of about 89 s will FAIL the picture-length check in `current` mode: expected, write the reason (R-TRL-03) and read the rest. `--out report.json` saves the report. The script exits 1 if any hard check FAILs (2 on a usage or input error); add `--no-fail-exit` to always exit 0. Leave `--thr` at its default 0.30 for a multi-camera cut. For a one-camera edit whose angle changes are crops of one frame, set `--thr 0.06`: at the default 0.30 the shot detector sees almost none of those cuts (a one-camera trailer with 82 real cuts registered 3 shots at the default). Feed it the trailer only (picture ends at or just after the last black); it is not built for the episode body and it measures the trailer window without the host message.
2. **Read the output.** It prints picture end, shot count, median shot, shots per 10 s, loudness and true peak, then one line per check marked PASS, FAIL (a hard check) or warn (a soft check), a hard-check score, and a manual checklist.
   - Hard checks in `current` mode: picture length 95-140 s (R-TRL-01); median shot 0.8-1.4 s (R-CUT-01); shots per 10 s 5.5-9.5 (R-CUT-01); ends on black for at least 1.4 s (3-5 s preferred; R-TRL-54); integrated loudness -19.5 to -13.0 LUFS; true peak at or below -0.5 (printed in dBFS by ffmpeg, a true peak when ffmpeg reports one; see the peak note in [00 Start here](00-start-here.md#peak-true-peak-and-sample-peak)); first frame not black (R-TRL-05). Which number is a target and which is a fail line is tabulated in [00 Start here](00-start-here.md#targets-measured-ranges-and-qa-fail-bands).
   - Soft checks (warn only): last 30 s slower than the rest (R-TRL-40); frame rate 24, 25 or 30; audio in the first 0.5 s; boom at the cut to black at or above -20 dBFS (R-TRL-53); the boom decays below -40 dBFS within 4 s; a near-silent beat before the end: at least one 0.25 s window below -40 dBFS, more than 1 s in and more than 3 s before the picture ends (the script tests for the window, not its length; R-TRL-39 gives 0.8-2.7 s before a hit and R-SND-07 gives 0.2-2.7 s at the name pivot; "near silence" is defined once in [00](00-start-here.md#near-silence-defined-once)).
   - Loudness window: the script reads the trailer picture only. The ranges in [10](10-sound.md) and [15](15-export-delivery.md) (-14.8 to -15.9 LUFS, LRA 4-8, R-SND-37) come from the 150 s opening files that include the host message. On the trailer picture alone the same four 2025-26 openings read -15.1 to -16.0 LUFS and LRA 4.3-6.2 (qa/trailer_calibration.json), so a trailer export at about -15 to -16 LUFS is on target; the hard band -19.5 to -13.0 holds seven of the eight measured openings.
   - `legacy` mode swaps in picture length 55-62 s (R-TRL-02), median shot 0.9-2.0 s and a black end of at least 1.2 s (R-TRL-60); the loudness, true-peak, first-frame, frame-rate, audio-in-first-0.5-s and near-silent-beat checks as above (no boom, decay or last-30-s check).
3. **Treat a FAIL as a prompt to look, not as a verdict.** The script sets no ship threshold. Open the frame or waveform at the flagged time and decide, then write the one-line reason (R-QA-02). Known false alarms from the calibration file: Zelenskyy (a news-style opening) runs 2.61 shots per 10 s and a 2.29 s median on the raw detector (about 5.4 shots per 10 s on the analyst's corrected count, R-CUT-35) and fails both pace checks; Tomlinson reads -24.9 LUFS on the trailer window (-23.5 on the 150 s file), about 9 LU under the other seven (-13.4 to -18.9), and fails the loudness check; Pearlman has no boom (R-SND-13) and Zelenskyy fades its black to silence (R-SND-12), so both can warn on the boom checks, and Tomlinson's boom (-22.7 dBFS) sits under the -20 line; Pearlman fails the last-30-s check (mean shot 1.07 s against 1.22 s earlier), while Greene passes it on the raw mean (1.64 s against 1.35 s) even though its last 10 s are fast by the analyst count (R-CUT-05). Raw scene-filter counts under-count dissolves and flashes, and cropdetect gives false letterbox widths on dark sets (R-QA-20) [A]. The audio checks read levels; they do not hear the mix.
4. **Work the manual checklist the script prints** (hook, words on screen, ident timing, value moment, low point, unpaid promises, B-roll relevance, meaning of the cut, nothing over the face, listening pass) using items 1 to 10 of the checklist below.
5. **Clear the consolidated checklist below, stage by stage.** Tick every box or write a one-line reason for the exception (R-QA-02). A good idea you cannot finish properly stays out: "99% is not in" [B] (R-QA-03).
6. **Release gate.** If any item fails and cannot be fixed, the trailer does not ship [B] (R-QA-01, R-QA-03, R-QA-04). After release, read the retention curve first and the comments on every platform next day, and change what repeats [B] (R-QA-08). Ignore the drop-off from scrolled-past hover previews.

## Decision points

### When a QA check fails

A FAIL is a prompt to look (step 3). When you look and the cut really is wrong, change it in the stage named here, then re-export and re-run. Do not patch the number: a flash added to raise the shot count or a gain move that hides a clipped mix fixes the script, not the trailer. The bands themselves, and why they differ from the targets, are in [00 Start here](00-start-here.md#targets-measured-ranges-and-qa-fail-bands). Tiers: the rule ids are A or B as in the ledger; the repair steps are craft defaults [C] unless a rule id is attached.

| check (current mode) | what a FAIL usually means | look first | change this | in which stage |
|---|---|---|---|---|
| picture length under 95 s | trailer shorter than the sample, or a 2024-look cut (89 s, expected), or a short source | is the file trimmed to the last picture frame; is the story sheet complete (hook, value, withheld item, final loop) | add the missing beat from the story sheet; do not shorten for a longer episode (R-TRL-04). For a 20-30 minute source keep the short length and write the reason ([05](05-cold-open-trailer.md#trailers-for-shorter-interviews)) | dialogue foundation, [05](05-cold-open-trailer.md) steps 2-3 and 12-16 |
| picture length over 140 s | trailer too long, or the file still carries the host message or boom tail | trim to the picture end plus the last black ([15](15-export-delivery.md) decision table) | cut the second value block first, then the weakest loop (table 5.8 in chapter 05; the length band is R-TRL-01) | dialogue foundation, steps 14-16 |
| shots per 10 s or median shot | see "Shot rate" below | | | picture pass, [06](06-cutting-grammar.md) |
| ends on black under 1.4 s, or no black | the file stops on picture, or the black was trimmed off | does the file end in black; the script measures the last black span | hold black 3-5 s (1.4 s is the measured floor, R-TRL-54), hit on its first frame | ending, [05](05-cold-open-trailer.md) steps 30-31; export trim |
| integrated loudness outside -19.5 to -13.0 LUFS | mix far too quiet or crushed, or the wrong window (host message included in a trailer-only judgement) | measure the trailer picture alone; compare with about -15 | raise or lower the whole mix and let the limiter catch peaks; do not normalise clip by clip (R-SND-37) | sound pass, [10](10-sound.md) step 9 |
| true peak above -0.5 | limiter ceiling too hot or missing | does the report say "true peak" or "sample peak"; re-measure the delivered file | set the limiter ceiling at about -1 dBTP and re-export (R-SND-39 [C]) | sound pass, [10](10-sound.md) step 9; [15](15-export-delivery.md) step 16 |
| first frame black | a fade-in or leading black | open frame 1 | trim to the guest on frame 1, voice on frame 1 (R-TRL-05) | dialogue foundation, [05](05-cold-open-trailer.md) step 6 |
| (soft) last 30 s not slower | ending cut as fast as the body | the last 30 s shot lengths | longer shots, a held guest or listening shot (R-TRL-40; Pearlman and Greene end fast in the ledger) | picture pass, [06](06-cutting-grammar.md) step 14 |
| (soft) boom level or decay | no hit, a weak one, or music still ringing | listen to the first black frame; Pearlman and the 2022 clips have none (R-SND-13) | low-frequency hit on the first black frame, tail below -40 dBFS within 4 s (R-TRL-53, A inferred from levels) | sound pass, [10](10-sound.md) step 6 |
| (soft) near-silent beat | no 0.25 s window below -40 dBFS | the name pivot | 0.2-2.7 s near silence, then the hit (R-SND-07) | sound pass, [10](10-sound.md) step 4 |
| (soft) frame rate, audio in the first 0.5 s | odd rate, or the voice starts late | the sequence settings; frame 1 | 24, 25 or 30; voice on frame 1 | ingest and export, [03](03-inputs-and-ingest.md), [15](15-export-delivery.md) |

**Shot rate (shots per 10 s or median shot fails).**

1. Decide whether the reading is real. The detector threshold decides what counts as a cut. At the default `--thr 0.30` it sees cuts between different cameras and misses cuts that are only a crop of one frame; a one-camera trailer with 82 real cuts registered 3 shots at 0.30. If your angle changes are crops, re-run with `--thr 0.06`. The reverse also happens: at 0.06 flashes, light leaks and fades can be counted as cuts, so compare with the shot sheet from `tools/measure.py <workdir> <clip> 0.06` and count by eye (R-CUT-35). Only trust a count that matches the picture. A news-style chronological interview reads about 2.6 per 10 s on the raw detector (Zelenskyy) and fails by design.
2. If the reading is real and **too few cuts** (under 5.5 per 10 s, or a median over 1.4 s): re-angle each continuous thought every 1.1-2.5 s with 1.0-1.3x crops (R-CUT-07, R-CUT-23); tighten the trims by removing incidental pauses (R-CUT-20); add silent host reaction cutaways of 0.9-2 s (R-CUT-10); put the dense bursts in the ident or proof montage (R-CUT-03); add a punch-in only where the table in [06](06-cutting-grammar.md) allows it. Stage: the picture pass ([06](06-cutting-grammar.md) steps 5-12), not the graphics or sound pass.
3. If the reading is real and **too many cuts** (over 9.5 per 10 s, or a median under 0.8 s): hold shots. Merge repeated framings, let a framing run up to about 4 s inside a thought (R-CUT-07), slow the last 30 s to 0-3 cuts per 10 s (R-CUT-05), and strip flash bursts that exist only to add cuts.
4. If you keep a cut that the script fails (news interview, one-camera crops that read low on any threshold), write the one-line reason (R-QA-02).

### The insider's revealed checklist items (15 exist; only six were named; single witness)
| Item | What it asks | Rules |
|---|---|---|
| Hook | Does it play to the amygdala; show who the guest is, what the topic is, relevance to as many people as possible | R-QA-01, R-TRL-05 to R-TRL-09 |
| Respect the audience | Simplest terms; viewers are not idiots | R-QA-11 |
| Respect the guest | Do not make the hook harsh at the guest's expense; let vulnerability breathe | R-QA-10, R-QA-11 |
| Moment of value | A free piece of wisdom, advice or framework | R-STO-10 |
| Justification | Every element explainable, or delete it | R-QA-02, R-TRL-66 |
| First principles | Tell a story, entertain, engage, offer value and a promise | R-STO-10 (source: the second interview with the insider, chapter 15.3) |

- Era: run `--mode legacy` only for a deliberate 2022 look; a 2025-26 trailer in `legacy` mode will fail on length.
- Episode type: a news or head-of-state trailer is chronological; expect pace and caption checks to read differently (R-TRL-61).
- Rush job: skip thumbnail testing, never the transcript reading (R-ROL-04, R-STO-01).

### Consolidated pre-delivery checklist (tier and rule id on each line)

*Story and selects*
- [ ] Whole transcript read before choosing thesis, template or lines [B] (R-STO-01, R-TRL-67).
- [ ] No AI picked the hook or wrote the story [B] (R-STO-02).
- [ ] "Jenny" test: what does an ordinary viewer gain; the hook is not the guest's fame alone [B] (R-STO-03, R-STO-05).
- [ ] One hat at a time; the story hat decides over marketing and data [B] (R-STO-17).
- [ ] Hook, title and thumbnail make the same promise [C] (R-TRL-68, R-PKG-01).
- [ ] No line changes meaning; every splice is covered by a black card, host line, B-roll or caption bridge [B] (R-QA-09, R-TRL-62, R-TRL-63).
- [ ] Respect for audience and guest: no out-of-context trigger word; a vulnerable moment is held, not shortened [A] (R-QA-10, R-QA-11, R-TRL-64).

*Trailer structure*
- [ ] Guest in the chair, speaking, in frame 1; never B-roll, an anchor or an announcer first [A] (R-TRL-05, R-TRL-06).
- [ ] Hook words on screen from the first second in a 2024-26 look [A] (R-TRL-09).
- [ ] Name ident at 11-24 s after a claim hook, 36-41 s after a value or demo hook, and before the long story [A] (R-TRL-17, R-TRL-18, R-TRL-24).
- [ ] One moment of value a viewer could keep, with at least one item withheld [A] (R-TRL-26, R-TRL-28, R-STO-10).
- [ ] A low point (colour-coded) and a lift, placed between 34% and 84% of the trailer [A] (R-TRL-35, R-TRL-36).
- [ ] Two or more unpaid promises; the last loop is the biggest; cut mid-clause, or after a host question with the guest listening, or after a host invitation [A] (R-TRL-48, R-TRL-49, R-TRL-58). 2022 look: finished statement instead (R-TRL-57).
- [ ] Picture length 1:40-2:15 (2025-26) or 57-60 s plus 7.3 s bumper (2022), counted to the last picture frame [A] (R-TRL-01, R-TRL-02). Not shortened for a longer episode [A] (R-TRL-04).
- [ ] Last 30 s slower, with a held guest or listening shot (2025-26) [A] (R-TRL-40).
- [ ] Cut to black on a sub-bass boom, black held 3-5 s (1.4 s minimum), then host message or DOAC ident [A] (R-TRL-53, R-TRL-54, R-TRL-59).

*Cutting*
- [ ] 5-9 shots per 10 s, mean shot 1.1-1.9 s [A] (R-CUT-01).
- [ ] Continuous thoughts of 15-50 s re-angled across 3-11 cuts, not strings of 3-10 s sound-bites [A] (R-TRL-33).
- [ ] Punch-in on an emphatic word held 0.5-0.7 s and no longer [A] (R-CUT-22).
- [ ] Host shots 5-21% of trailer shots; guest 30-52% [A] (R-CUT-09).
- [ ] No readable lips over audio from another take [C] (R-CUT-31).

*B-roll and archive*
- [ ] Every B-roll shot pictures a spoken word; delete any you cannot tie to one [A] (R-BRL-01, R-QA-02).
- [ ] No raw stock: each clip is graded, windowed, overlaid or captioned [A] (R-BRL-14, R-QA-15).
- [ ] No still shown bare: frame, vignette, slow push, blur-resolve in [A] (R-BRL-09).
- [ ] Archive in a soft window when old or degraded, full frame for success [A] (R-BRL-10).
- [ ] AI footage, if used, is animated a little and the real footage is graded toward it [B] (R-LOOK-16, R-LOOK-17).

*Captions and type*
- [ ] Captions burned in on 2024+ trailers; none in the 2022 look [A] (R-CAP-01).
- [ ] 60-70% of trailer seconds carry text (about 95% only for a chronological documentary trailer) [A] (R-CAP-02).
- [ ] Stacks of 1-4 lines, beside the face, never over the eyes, mouth or face [A] (R-CAP-07, R-CAP-08).
- [ ] Speaker white, host amber, one emotional word per stack in the episode's single red shade; a soft drop shadow, no outline on body captions [A] (R-CAP-24, R-CAP-28, R-CAP-25, R-CAP-30).
- [ ] Word-by-word pop at the spoken word, no scale, slide or per-letter animation; blur-resolve 4-12 frames on emphasis words [A] (R-CAP-33, R-CAP-35).
- [ ] Swear words asterisked [A] (R-CAP-41).

*Graphics and transitions*
- [ ] No bumper on a 2024-26 trailer; no name lower third on a guest-led trailer [A] (R-GFX-06, R-GFX-08).
- [ ] Name card 1.4-3.7 s (credential sequence 5.5-12 s) [A] (R-GFX-09).
- [ ] Hard cuts by default; a transition only for emphasis [A] (R-GFX-52).
- [ ] Letterbox only for an actor's hook or ident, and opened again [A] (R-LOOK-12).

*Look*
- [ ] Graded to this episode's set, no shared LUT; face the brightest thing; vignette; no grain on interview shots [A] (R-LOOK-01, R-LOOK-02, R-LOOK-04, R-LOOK-10).
- [ ] B&W or desaturation on the low point, colour back on the hopeful line [A] (R-LOOK-06).
- [ ] Broadcast clips left in native colour; host message darker and warmer than the interview [B] (R-LOOK-05, R-LOOK-03).

*Sound*
- [ ] Licensed library music chosen genre-first; tone matches the guest and the goal [B] (R-SND-01, R-SND-03, R-SND-04).
- [ ] Near-silence of 0.2-2.7 s before the hit; the last 2-9 s thinned before the black [A] (R-TRL-39, R-SND-07, R-SND-08).
- [ ] The boom is low-frequency only (under 150 Hz) and the host or ident sound starts within 0.3 s of the black ending [A] (R-SND-10, R-SND-11).
- [ ] Opening about -15 LUFS, LRA 4-8, true peak at or below about -0.5 dBTP [A] (R-SND-37, R-SND-38).
- [ ] No music bed under the interview body; clean floor between phrases [B] (R-SND-42).

*Episode body and breaks ([12 full episode](12-full-episode.md))*
- [ ] About 3.2 cuts per minute, no speed-up; guest pauses kept [A] (R-EPI-06, R-ING-10).
- [ ] Nothing on screen in the interview apart from photo cards, the read machinery and one-off notices [A] (R-EPI-10).
- [ ] Every chapter starts on the host asking, with no card [B] (R-EPI-05).
- [ ] Trailer not paid off at the top of the episode [B] (R-EPI-18).
- [ ] Reads: bookend, progress bar, logo sting, typed-URL CTA, about 3 LU hotter, no "Sponsored" label [B] (R-EPI-12 to R-EPI-14).
- [ ] Closing shot, fade to black, 9.3 s end card [B] (R-EPI-15, R-EPI-16).

*Packaging*
- [ ] Thumbnail: 1280 x 720, black ground, DOAC box top-left, two faces, one red box, 4-8 words [A] (R-PKG-02 to R-PKG-07).
- [ ] Thumbnail line is not the title's wording or the trailer's first line [A] (R-PKG-09).
- [ ] Title: "Name: claim! claim!", Title Case, 86-98 characters (2025-26; 69-99 across all eight measured) [A] (R-PKG-11).
- [ ] Description in the 8-part order; chapter list equals the `chapters` field; no stray lines [A] (R-PKG-18, R-PKG-25).
- [ ] Variants changed one variable at a time [B] (R-QA-07).

*Delivery and release*
- [ ] Frame rate, size, loudness per [15 export and delivery](15-export-delivery.md) [A/B] (R-ING-01, R-DEL-02).
- [ ] Private-link monetisation check; no subtitle file; dubs attached [B] (R-DEL-06, R-DEL-04, R-DEL-03).
- [ ] The trailer was not shown to the guest before release [B] (R-QA-22, R-ROL-08).
- [ ] Every element can be justified in one line; the cut is 100% right now, not 99% [B] (R-QA-02, R-QA-03).
- [ ] Release slot set (Monday or Thursday about 08:00 UK); comments read the next day [A/B] (R-PKG-28, R-QA-08).

*Clips and shorts ([13 clips and shorts](13-clips-and-shorts.md))*
- [ ] Clip opens on the host's question, no graphics, about 3 cuts per minute, hard cut to the 9.5 s end card, deep link verified [A/B] (R-CLP-02 to R-CLP-10).
- [ ] Short is one system, not a blend: System 1 or System 2 [B] (R-CLP-12, R-CLP-18).

## Checks before you move on
- [ ] `qa/doac_qa.py` run on the trailer export in the right mode; every FAIL and warn looked at on frames or waveform and explained in one line.
- [ ] The ten manual items the script prints are ticked.
- [ ] Every stage group in the consolidated checklist is ticked, or has a written reason for the exception.
- [ ] The six known checklist items (hook, respect for audience, respect for guest, value, justification, first principles) are answered.
- [ ] You are at 100% on the cut, not 99% (R-QA-03).

## Common mistakes
- Opening on an announcer, B-roll or the guest's back (the origin of the guest-first rule) [A] (R-QA-13, R-TRL-06).
- Giving away every answer, or making every beat a cliffhanger [B] (R-QA-14).
- Leaving a viewer "empty": no moment of value [A] (R-STO-10).
- Softening a grim topic into a positive feeling when the aim is action [B] (R-STO-09).
- Shortening an emotional beat after pushback from another team (the insider's biggest regret) [A] (R-QA-10, R-ROL-07).
- Dropping stock in raw, or leaving AI footage static [A/B] (R-BRL-14, R-LOOK-17).
- Using outside numeric rules as DOAC's: length bands, 7-13 statements, question share, pattern interrupts at 30% and 80% [A] (R-QA-18).
- Trusting machine measurements without a frame check (R-QA-20).
- Putting captions, lower thirds or cards in the body (R-EPI-10).
- Adding effects "because it was cool": if that is the only reason, delete it [B] (R-QA-02).
- Copying another podcast's promo or the format that just went viral [B] (R-QA-12).
- Hard-coding the insider's gender psychology [B] (R-QA-21).
- Releasing below 100% [B] (R-QA-03, R-QA-04).

## Reference frames
No images ship with this repository. Look these frames up in the public videos named.

| Source | Time | What it shows | Rules |
|---|---|---|---|
| br5jH40svQ4 (ADE, 2022 opening) | 9.4-12.15 s | Strip: a crowd, then the back of a figure in a tunnel, and a window shrunk on black. No guest face. The origin of the "never open on B-roll or an announcer" rule | R-QA-13, R-TRL-06 |
| 5sCGZAcXKWg (HAR) | 134-148 s | Ending: the guest held at the end of the trailer, the black card, then the host to camera after it. Hold the vulnerable moment before the cut | R-QA-10, R-TRL-52, R-TRL-59 |
| 5x9dkYIRb58 (ZEL) | 114 s | The host's question in amber, partly blurred at the end of the words, as the open loop | R-STO-13 |
| QMzxNfX-uAg (MCC) | 58.7 s | Blurred "and then" over a serif "NO.3" on the host. The list gives items and then withholds item 4 | R-STO-10, R-TRL-28 |
| 5sCGZAcXKWg (HAR) | 33.9 s | The "DUMMY IN THE ROOM" card, then a blurred-in caption building over the guest: the single moment of value | R-STO-10, R-STO-12 |

## Gaps
- Nine of the insider's 15 checklist items are unknown. A longer interview or a DOAC internal document would settle it.
- No performance data exists (retention, click-through, A/B results), so every "this works" in the checklist is a measured pattern plus the insider's reasoning, not proof.
- The machine script never listens: boom, near-silence and loudness are read from levels, and the hook, emphasis, B-roll relevance and the open loop need a human. Craft default [C]: after the script, do one listening pass with the dialogue muted (music against the tone), one with only sound design, and one with everything on, as the insider's layer review does (R-ROL-03).
- There is no equivalent script for the episode body, clips or shorts; use the checklist above.
