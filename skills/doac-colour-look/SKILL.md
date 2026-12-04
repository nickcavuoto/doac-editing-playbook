---
name: doac-colour-look
description: "Colour and look for a DOAC-style edit with a manual-grading discipline. Use when the user says: grade this, colour correct, match the colour, look and feel, black and white on the low point, vignette, desaturate, light leak, fix the skin tone, the shots do not match, apply a LUT, auto colour. Grade by hand per episode, face brightest, beat colour, treat footage by type, and report a before and after instead of silently changing a grade."
title: "Skill: doac-colour-look (manual grade, beat colour, report before and after)"
summary: "Describe and review the picture: a low-key face-brightest grade per set, vignette, black and white as a beat colour, the host message darker and warmer, treatment by footage type, light leaks, one deliberate imperfection per hook. Colour is judged by eye; a proposed change is a reported before and after, never an automatic edit."
status: "working draft, unofficial independent study"
evidence tier mix: "Grade character and beat colour are A (eight openings). Host-message grade and body grade are B (one episode, 360p copy). Lumetri and vignette values are outside rebuilds (C). The manual-grading and report-not-apply discipline is a craft rule (C) that this skill makes mandatory."
---

# doac-colour-look

Unofficial independent study. Distils chapter [11 Colour and look](../../docs/11-colour-and-look.md) and [colour-grading](../../playbooks/colour-grading.md). Agent role: colour-advisor writes `colour-notes.md` and before and after stills (stage 8); the editor of record grades. Footage treatment overlaps with [doac-broll-archive](../doac-broll-archive/SKILL.md).

## The discipline (mandatory) [C]

1. **Grade by hand, by eye**, judged against a reference frame from the episode's own set. Scopes are a sanity check only.
2. **Report, do not apply.** If you or an agent think a shot needs a change beyond the approved grade, produce a before and after pair (same frame, same time, same crop) with one line on what you saw and what you propose, and wait for a yes. A measured gap ("this camera sits 5% brighter") is a report, not an instruction. Never ship a colour change unasked.
3. **If the picture was already graded elsewhere, leave that grade untouched** and report.
4. **No auto-match, auto-correct or one LUT across episodes.** There is no single DOAC LUT: the openings differ (teal, tungsten, black void, cool grey) (R-LOOK-02 [A]).

## Inputs

The locked cut, `brief.json` (era, palette), a reference frame per set, stills from each camera.

## Steps

1. **Grade each episode to its own set [A]** (R-LOOK-01, R-LOOK-02): guest low-key, face the brightest thing, background darker and cool or neutral, one warm practical, warm skin; deep blacks (six clips) or lifted (two trailers). Reference figures for the one measured full episode (360p, B): mean luma 67-86 of 255, 1st percentile 0, 10-26% of pixels under luma 16, 99th percentile 176-194, red minus blue +12 to +23. Describe, do not copy. No drift within an episode.
2. **Vignette [A]** (R-LOOK-04): on interview shots (more where text will go) and archive stills. Outside rebuild (C): Lumetri vignette Amount -0.6, Midpoint 50, Roundness 0, Feather 50. Judge by eye.
3. **Beat colour [A]** (R-LOOK-06): black and white or full desaturation as the colour of a beat (ident, low point, evidence); colour returns on the hopeful line (seven of eight openings). The low point sits at 34-84% of a trailer (R-TRL-35).
4. **Host-to-camera message [B]** (R-LOOK-03, R-EPI-02): darker and warmer than the interview, about 30% lower mean luma (48-51 against 67-69), mean RGB about (57, 50, 45) against (81, 66, 61). Inside trailers, host shots are graded like the guest.
5. **Treat footage by type [A/B]** (R-LOOK-05, R-LOOK-07 to R-LOOK-10, R-BRL-12 to R-BRL-14): interview graded per set with a vignette and no grain; broadcast clips left in native colour; stock tinted to the beat with one dominant colour and worked on; archive photos with a white frame, vignette and soft blur-in; old footage in a soft-edged window with dust and gate marks, sharpening toward the present; negative or tragic beats B&W with a vignette and colour back on the hopeful line; add chromatic aberration or RGB split to treated stills and glitch transitions (R-LOOK-09); no grain on interview footage (R-LOOK-10).
6. **AI footage [B]** (R-LOOK-16, R-LOOK-17): grade the real footage toward the AI plate (lower the light, a little blue) and animate the AI footage a little; never leave it static or mismatched.
7. **Light leaks, flares, letterbox [A]** (R-LOOK-11, R-LOOK-12): one to three leaks per trailer, about 0.4 s each; letterbox only for a Hollywood actor's hook or ident and never kept ([`../../components/letterbox-bars/`](../../components/letterbox-bars/)).
8. **One deliberate imperfection per hook [A existence, B principle]** (R-LOOK-13 to R-LOOK-15): start a shot defocused and pull to sharp, hold a soft blur, or add a virtual pan on the music; pick host reaction frames as imperfections; a genre flip may add a Dutch angle with a small focus pull. No values are given. See [doac-cutting-and-zooms](../doac-cutting-and-zooms/SKILL.md).
9. **Build the grade (craft default, C):** exposure and contrast so the face is brightest; cool the wall and shadows, keep skin warm; the vignette; then per-beat treatments on their own clips or adjustment layers. No source gives DOAC's settings.
10. **Sanity check after the eye:** `ffmpeg -i clip.mp4 -vf signalstats,metadata=print:key=lavfi.signalstats.YAVG -f null -` prints average luma per frame (0-255). Use it to confirm the face region is not darker than the wall and that cameras sit within a few percent; report gaps with a before and after. Never normalise to the measured DOAC figures.

## Report template

| field | content |
|---|---|
| frame | file, time, frame number |
| seen | plain words (for example, the face is darker than the wall at 12.4 s) |
| before / after | two stills, same crop |
| proposed change | what, how much, on which clip or adjustment layer |
| rule and tier | for example R-LOOK-01 [A] |
| status | proposed, approved by (name), applied by (name) |

## Outputs

`colour-notes.md` (example: [`../../process/examples/colour-notes.md`](../../process/examples/colour-notes.md)) with the report rows and stills; the approved grade by the editor of record.

## QA gates

Face brightest; grade per episode, no preset LUT; interview and archive stills vignetted, no interview grain; B&W only as a beat colour with colour back on the hopeful line; broadcast clips native, stock and archive treated; one to three leaks; one imperfection per hook; real footage beside AI footage graded toward the AI plate; every colour change beyond the approved grade is a reported before and after.

## Common mistakes

- One LUT for every episode (R-LOOK-02); film grain on the interview (R-LOOK-10).
- Matching broadcast clips to the interview (R-LOOK-05).
- Raw stock (R-LOOK-18); static AI footage next to real footage (R-LOOK-16, R-LOOK-17).
- A static or degrade layer over the start of a transition (R-LOOK-21).
- Treating measured luma or saturation as targets; auto-applying any grade.

## Evidence limits

No 4K download, waveform or vectorscope was analysed; hex and luma come from compressed copies. DOAC's grading tool and settings are unknown. The body grade is one episode.
