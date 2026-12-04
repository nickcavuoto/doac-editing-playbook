---
title: "Playbook: colour and look (grade by hand, report before and after, never auto-apply)"
summary: "How to grade a DOAC-style episode or trailer: low-key face-brightest grade per set, vignette, black and white and desaturation as beat colour, treatment by footage type, light leaks, one deliberate imperfection, matching AI footage, and the discipline of reporting a before/after instead of silently changing a grade."
status: "working draft, unofficial independent study"
evidence tier mix: "Grade character and beat colour rules are A (eight openings). Host-message grade and body grade are B (one episode, 360p copy). Lumetri and vignette values are outside rebuilds (C). The manual-grading and report-not-apply discipline is a craft rule (C) that this playbook makes mandatory."
---

# Playbook: colour and look

> Unofficial independent study. The numbers describe DOAC's picture as measured on compressed copies (720p stills, one 360p episode). They are not targets to hit by metric. Colour is judged by eye, and a grade is never applied automatically.

**What you will make.** A picture whose guest is low-key, face-brightest and warm against a cooler, darker background, with colour used as a beat (black and white on a low point, colour back on the hopeful line), treated archive and stock, and a log of every change. Chapter: [11 Colour and look](../docs/11-colour-and-look.md). Rules: R-LOOK-01 to R-LOOK-21.

## The discipline (read first) [C, mandatory]

1. **Grade by hand, by eye.** Every step below is a manual step done by the editor of record, judged against a reference frame from the episode's own set. Use scopes only as a sanity check.
2. **Report, do not apply.** If you (or an AI agent) think a shot needs a colour change beyond the approved grade, produce a **before and after** pair (same frame, same time) with one line saying what you saw and what you propose, and wait for a yes. Never ship a colour change unasked. A measured gap ("this camera sits 5% brighter") is a report, not an instruction.
3. **If the picture was already graded elsewhere, leave that grade untouched** and report instead of changing it.
4. **Do not auto-match, auto-correct or apply a LUT across episodes.** One DOAC LUT does not exist (R-LOOK-02 [A]): the openings differ (teal, tungsten, black void, cool grey).

## Report template (use for every proposed change)

| field | content |
|---|---|
| frame | file, time, frame number |
| seen | what is wrong or different, in plain words ("face is darker than wall at 12.4 s") |
| before / after | two stills, same crop |
| proposed change | what, how much, on which clip or adjustment layer |
| rule and tier | e.g. R-LOOK-01 [A] |
| status | proposed / approved by <name> / applied by <name> |

Agents use `colour-notes.md` (see [`../process/examples/colour-notes.md`](../process/examples/colour-notes.md)) as this log.

## Steps (manual)

### 1. Grade each episode to its own set [A] (R-LOOK-01, R-LOOK-02)

Make the guest low-key: the face is the brightest thing, the background darker and cool or neutral, one warm practical, warm skin. Examples: cool blue-teal shadows with heavy vignette; warm skin on a lilac-grey wall with a practical lamp and deep blacks; warm tungsten with deep blacks; a black void with side light and a rim on the beard. Within one episode the grade does not drift (one episode checked, 1500-7000 s, B). Reference figures for the one measured full episode (360p, 8-bit, B): mean luma 67-86 of 255, 1st percentile 0, 10-26% of pixels under luma 16, 99th percentile 176-194, R minus B +12 to +23, mean saturation 14-26. Deep blacks in six clips; two trailers lift them. Describe, do not copy.

### 2. Vignette [A] (R-LOOK-04)

Vignette interview shots, more on the side or bottom where text will go, and vignette archive stills. Outside rebuild value (tier C, not DOAC): a Lumetri vignette of Amount -0.6, Midpoint 50, Roundness 0, Feather 50; another reading of -5 is probably the control's end stop. Judge by eye.

### 3. Beat colour [A] (R-LOOK-06)

Use black and white or full desaturation as the colour of a beat: an ident, a low point, evidence. Bring colour back on the hopeful line (seven of eight openings; one has none). Timings seen: B&W ident 25.4-26.88 s and last shot desaturating 109.8-111.5 s; guest desaturating 111-113 s; B&W 45.92-49.6 s with colour back at 49.6 s. The low point sits between 34% and 84% of a trailer (R-TRL-35).

### 4. Host-to-camera message [B] (R-LOOK-03, R-EPI-02)

Grade the host's solo message darker and warmer than the interview: about 30% lower mean luma (48-51 against 67-69), mean RGB about (57, 50, 45) against (81, 66, 61). Inside the trailers, host shots are graded like the guest.

### 5. Footage by type [A/B] (R-LOOK-05, R-LOOK-07 to R-LOOK-09, R-BRL-12 to R-BRL-14)

| footage | do | do not |
|---|---|---|
| interview | grade per set, vignette, no grain | one LUT for every episode |
| broadcast or TV clip | leave native colour (descriptive) | match it to the interview |
| stock | tint to the beat with ONE dominant colour (cold blue for a talent show, orange-red for concert, orange night wash, red wash); work on it | drop in raw |
| archive photo | white print frame, vignette, soft blur-in | leave it flat |
| old or degraded footage | soft-edged window, dust and gate marks, B&W or tint; sharpen toward the present | grain on interview footage |
| negative or tragic beat | B&W or desaturate, vignette; colour returns on the hopeful line | stay desaturated after the lift |
| AI-made footage | grade the REAL footage toward the AI plate (lower the light, a little blue) and animate the AI footage a little | leave it static or mismatched (R-LOOK-16, R-LOOK-17) |

Add chromatic aberration or an RGB split to treated stills and glitch transitions (R-LOOK-09). No grain on interview footage; dust, scratches or grain on archive and card textures only (R-LOOK-10; 720p cannot show fine grain, so "not visible" is not "absent in the source").

### 6. Light leaks, flares, letterbox [A] (R-LOOK-11, R-LOOK-12)

One to three light leaks or flares per trailer, about 0.4 s each. Letterbox only for a Hollywood actor's hook or ident, and never keep it; see [`../components/letterbox-bars/`](../components/letterbox-bars/).

### 7. One deliberate imperfection per hook [A existence, B principle] (R-LOOK-13 to R-LOOK-15)

Start a shot defocused and pull to sharp, hold a soft blur, or add a virtual pan on the music. Pick host reaction frames as imperfections, often not from the moment the guest says the line. For a genre flip add a Dutch angle with a small focus pull. No radius, pull length or travel is given. See [zoom-ins-and-punch-ins](zoom-ins-and-punch-ins.md).

### 8. Build the grade (craft default, not DOAC evidence) [C]

In Lumetri Color or the Resolve Color page, in this order: exposure and contrast so the face is the brightest region; cool the wall and shadows, keep skin warm; the vignette; then per-beat treatments on their own clips or adjustment layers. No source gives DOAC's grading settings. Do not match B-roll to the interview. Do not copy any grade across episodes.

### 9. Sanity check with numbers, after the eye

A quick luma read: `ffmpeg -i clip.mp4 -vf signalstats,metadata=print:key=lavfi.signalstats.YAVG -f null -` prints average luma per frame (0-255). Use it to confirm the face region is not darker than the wall and that interview shots across cameras are within a few percent; report gaps with a before/after (discipline step 2). Never normalise the picture to the measured DOAC figures.

## Decision table: look by beat [A]

| beat | picture treatment |
|---|---|
| guest on camera | low-key, warm skin, cool wall, vignette |
| ident or name card | B&W or heavy flash; letterbox for an actor |
| low point | B&W or desaturate; colour returns on the hopeful line |
| old footage, memory | soft window, dust, gate; sharpen toward the present |
| evidence under a fact | B&W, vignette, tint; subtitle |
| bridge from story to proof | one 0.4 s light leak |
| host to camera after the black | darker, warmer than the interview |
| genre flip | Dutch angle plus focus pull |

Era: the 2022 look (cool grey with warm brass; near-black set with a cool blue jacket) and the 2025-26 look (warm tungsten or a black void) share the same low-key rule; the difference is the graphics and caption layer, not the guest grade.

## Checks

- [ ] The guest's face is the brightest area; the background is darker; one warm practical.
- [ ] The grade is per episode; no preset LUT was carried over.
- [ ] Interview and archive stills have a vignette; interview has no grain.
- [ ] B&W or desaturation only as a beat colour; colour returns on the hopeful line.
- [ ] Broadcast clips in native colour; stock and archive are treated.
- [ ] Light leaks and flares: one to three, about 0.4 s each.
- [ ] One deliberate imperfection in the hook.
- [ ] Real footage beside AI footage was graded toward the AI plate.
- [ ] Every colour change beyond the approved grade is a reported before and after, not an applied edit.

## Common mistakes

- One LUT for every episode (R-LOOK-02).
- Film grain on the interview (R-LOOK-10).
- Colour-matching broadcast clips to the interview (R-LOOK-05).
- Raw stock (R-LOOK-18). Static AI footage next to real footage (R-LOOK-16, R-LOOK-17).
- A static or degrade layer over the start of a transition (R-LOOK-21, R-GFX-55).
- A black void behind a scaled-down clip (R-TOOL-13).
- Treating measured luma or saturation as targets; auto-applying any grade.

## Evidence limits

No 4K download, waveform or vectorscope was analysed; hex and luma values come from compressed copies. DOAC's grading tool and settings are unknown. The body grade is one episode.
