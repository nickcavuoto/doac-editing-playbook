---
title: "11. Colour and look"
summary: "Give each episode its own grade and the DOAC look: low-key guest with the face brightest, vignette, colour as a beat, treated archive and stock, and one deliberate imperfection per hook."
status: draft for review; unofficial independent study
evidence tier mix: "tier tags in this chapter: A x11, B x7, C x2; basis labels per step (Measured, Insider (single witness), Outside analysis, Outside rebuild, Reader inference, Craft default)"
---

# 11. Colour and look

Previous: [10-sound](10-sound.md) | Next: [12-full-episode](12-full-episode.md)

Tier key used in every step: [A] measured on real DOAC footage in 2 or more files, or measured and matched by the insider; [B] one file, one insider statement, or an outside analyst with evidence; [C] craft default or outside claim without evidence (not DOAC evidence). "Insider" always means one witness (DOAC's trailer lead) across four interviews. Rule ids (R-CAP-14 and so on) are the stable ids used across this playbook.

Recipe ids (S1, G6, T5 and similar) refer to [17-tool-recipes](17-tool-recipes.md). This is an unofficial, independent study of the Diary of a CEO format; every value is a measurement, an insider claim, an outside rebuild or a craft default, as labelled.

Outside source ids used in this chapter: 3v4N = outside tutorial video 3v4N4BwNnvk; mkpt1 and mkpt2 = outside tutorial video mkptFpHmneg. Other source ids (insider interviews) are listed in [18-glossary-and-sources](18-glossary-and-sources.md).

## Goal

Give each episode its own grade and the DOAC look: low-key guest with the face brightest, vignette, colour as a beat, treated archive and stock, and one deliberate imperfection per hook.

## Time budget

Not stated.

## Evidence

The look rules are mostly A but judged from 720p H.264 stills (360p for the full episode) with hex values estimated from compressed frames; nobody had source files, a scope or a LUT. The rules say what the picture does, never "apply this LUT". Imperfection values and AI grade-matching are insider only (B).

## Inputs
- The cut with captions, graphics and B-roll in place ([chapter 06, cutting grammar](06-cutting-grammar.md) to [chapter 09, B-roll, stills and archive](09-broll-stills-archive.md)).
- A reference frame from the episode's own set and one or two reference frames of the look you want.
- Knowing who grades. Colour is judged by eye and never auto-graded. Every grading step below is a manual step done by eye, and any gap you find is reported with a before and after, not auto-applied. If the picture has already been graded elsewhere, leave that grade untouched and report instead of changing it.

## Steps
1. Grade each episode to its own set; do not apply one DOAC LUT [A] (R-LOOK-02). The openings differ: Greene teal, McConaughey tungsten, Zelenskyy a black void, Adesanya a cool grey. Within one episode the grade does not drift (McConaughey full episode, frames from 1500 to 7000 s, B). Judge by eye against your reference frame; the numbers below describe DOAC's picture and are not targets to hit by metric.
2. Make the guest low-key: the face is the brightest thing, the background darker, cool or neutral, with one warm practical and warm skin [A] (R-LOOK-01). Examples: Greene cool blue-teal shadows and mids with a heavy vignette; Hart warm skin on a lilac-grey wall with a practical lamp and deep blacks; McConaughey warm tungsten, deep blacks; Zelenskyy a black void with side light and a rim on the beard. Reference figures for the McConaughey full episode (360p, 8-bit, B): mean luma 67-86 of 255, 1st percentile 0, 10-26% of pixels under luma 16, 99th percentile 176-194, R minus B +12 to +23, mean saturation 14-26. Blacks are deep in six clips; Tomlinson and Pearlman lift them.
3. Vignette the interview shots, more heavily on the side or bottom where text will go, and vignette archive stills [A] (R-LOOK-04). OUTSIDE REBUILD value (3v4N, tier C): Premiere Lumetri vignette Amount -0.6, Midpoint 50, Roundness 0, Feather 50; the -5 reading in one mkpt2 frame is the control's end stop and probably misread.
4. Grade a host-to-camera message darker and warmer than the interview, about 30% lower mean luma (host solo intro 48-51 against 67-69 for the interview host) [B] (R-LOOK-03, one episode). Inside the trailers the host shots are graded like the guest.
5. Use black and white or full desaturation as the colour of a beat: an ident, a low point, evidence. Bring colour back on the hopeful line [A] (R-LOOK-06; seven of eight openings, Pearlman has none). Timings: McConaughey B&W ident 25.4-26.88 s and last shot desaturating 109.8-111.5 s; Zelenskyy guest desaturates 111-113 s; Tomlinson B&W 45.92-49.6 s with colour back at 49.6 s.
6. Leave broadcast and TV clips in their native colour; treat stock, photos and archive [B] (R-LOOK-05, descriptive: Pearlman TV clips bright and saturated, not matched).
7. Tint stock with one dominant colour per beat to carry the mood [A] (R-LOOK-08): Tomlinson cold blue for X Factor (39.6, 54.4 s) and orange-red concert shots 70.5-71.0 s; Zelenskyy orange night wash 23.7-29.6 s; Hart red wash at 43.36 s and 64.76 s; Adesanya blue crowd.
8. Treat archive as degraded media [A] (R-LOOK-07): a soft-edged window, dust and gate marks for old footage; B&W with vignette and a green or yellow tint for documentary evidence; and let it sharpen toward the present (Hart VHS 40.5-41.7 s and 48.7-52.8 s, sharp arena wide at 107.72 s). Add chromatic aberration or an RGB split to treated stills and glitch transitions [A] (R-LOOK-09).
9. No grain on interview footage. Allow dust, scratches or grain on archive and card textures only [A] (R-LOOK-10); 720p cannot show fine grain, so "not visible" is not "absent in the source".
10. Light leak or lens flare, sparingly: about 0.4 s each, one to three per trailer [A] (R-LOOK-11; Grover 40.56-40.94 s, McConaughey flares at 61.88, 78.4, 90.04 s). Letterbox only a Hollywood actor's hook or ident, and never keep it [A] (R-LOOK-12; see [chapter 08, graphics](08-graphics.md) step 7).
   - Component: ../components/letterbox-bars/
11. Add one small deliberate imperfection per hook or sequence so a shot feels raw [A for the existence of the devices, insider single witness for the principle] (R-LOOK-13): start a shot defocused and pull to sharp (Tomlinson 14.6-18.7 s reveal, focus pull 14.7-16.3 s, fades up from black; Zelenskyy 96.04 s starts defocused), hold a soft blur, or add a virtual pan on the music. No blur radius, pull length or pan travel is given. OUTSIDE REBUILD starting values (tier C): Gaussian Blur 40-50 to 0 over 2-4 frames for a blur-through ([chapter 06, cutting grammar](06-cutting-grammar.md) step 18); a ZOOM adjustment layer with Position and Scale keys as a virtual camera, Scale about 140 (?) (mkpt2). Pick host reaction frames as imperfections, often not from the moment the guest says the line [B] (R-LOOK-14). For a genre flip add a Dutch angle (a zoom with slight rotation) and a small focus pull "as if the camera person wasn't ready" [B] (R-LOOK-15, no degrees or duration). Edits should not be noticed.
12. Match AI-made footage to the real footage. Grade the REAL footage toward the AI plate: lower the lighting and add a little blue [B] (R-LOOK-16). Animate AI footage a little (slow push, motion) [B] (R-LOOK-17). Never drop stock in raw [B] (R-LOOK-18). To make low-quality AI material look chosen, add a pixel or TV-static texture and ramp it in only after the new picture is fully visible [C, OUTSIDE REBUILD] (R-LOOK-21).
13. Build the grade by hand (craft default [C], not DOAC evidence; no source gives DOAC's grading settings). In Premiere Lumetri Color or Resolve's Color page, work in this order: exposure and contrast so the face is the brightest region; cool the wall and shadows, keep skin warm; add the vignette; then the per-beat treatments above on their own clips or adjustment layers. Use scopes only as a sanity check and judge by eye. Do not match B-roll to the interview, and do not copy any grade across episodes.
14. Report, do not apply. For anything you think needs a colour change beyond the approved grade, send a before and after for approval; do not ship it unasked.

## Decision points
Look by beat [A] (R-LOOK-01 to R-LOOK-12):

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

Treatment by footage type:

| footage | do | do not |
|---|---|---|
| interview | grade per set, vignette, no grain | one LUT for every episode |
| broadcast or TV clip | native colour | match to the interview |
| stock | tint to the mood, work on it | drop in raw |
| archive photo | white print frame, vignette, soft blur-in | leave it flat |
| AI footage | animate a little; pull the real footage toward it | leave it static or mismatched |

Era: the 2022 look (Adesanya cool grey with warm brass, Grover near-black set with a cool blue jacket) and the 2025-26 look (warm tungsten or a black void) share the same low-key rule; the difference is the graphics and caption layer, not the guest grade.

## Checks before you move on
- [ ] The guest's face is the brightest area and the background is darker; one warm practical, warm skin.
- [ ] The grade is per episode; no preset LUT was carried over.
- [ ] Interview shots and archive stills have a vignette; interview shots have no grain.
- [ ] B&W or desaturation is used only as a beat colour, and colour returns on the hopeful line.
- [ ] Broadcast clips keep native colour; stock and archive are treated.
- [ ] Light leaks and flares: one to three, about 0.4 s each.
- [ ] One deliberate imperfection exists in the hook.
- [ ] Real footage beside AI footage was graded toward the AI plate.
- [ ] Every colour change beyond the approved grade has been reported as a before and after, not applied.

## Common mistakes
- Applying one LUT to every episode (R-LOOK-02).
- Adding film grain to the interview (R-LOOK-10).
- Colour-matching broadcast clips to the interview (R-LOOK-05).
- Dropping raw stock in (R-LOOK-18).
- Letting AI-made footage sit static next to real footage (R-LOOK-16, R-LOOK-17).
- Putting a static or degrade layer over the start of a transition (R-LOOK-21).
- Leaving a black void behind a scaled-down clip (R-TOOL-13).
- Citing any outside rebuild value as DOAC's own.
- Treating measured luma or saturation figures as targets, or auto-applying a grade.

## Reference frames

Look these up yourself; no images ship with this playbook. Each entry gives the source, the time, what the frame shows, and the rule ids it supports.

- **McConaughey trailer opening (video id QMzxNfX-uAg), time 0:00.3.** Warm tungsten wall lamp, deep blacks, the face the brightest area, letterbox bars top and bottom. Look at the low-key set. Rule ids: R-LOOK-01, R-LOOK-12.
- **Zelenskyy trailer opening (video id 5x9dkYIRb58), time 117.5.** A black-void set with the face and hands lit and the jacket falling into black. Look at the face against a black ground. Rule ids: R-LOOK-01.
- **Greene trailer opening (video id yrwSOMFZvHY), time 44, 51, 84, 98 s.** A cool grey vignetted interview shot, a lightbulb on black under a white caption, a guest shot with a red word, the host. Look at the vignette and the cool grade. Rule ids: R-LOOK-04, R-LOOK-06.
- **McConaughey trailer opening (video id QMzxNfX-uAg), time 111.0 s.** The last guest shot with colour mostly drained. Look at colour used as the ending beat. Rule ids: R-LOOK-06.
- **McConaughey trailer opening (video id QMzxNfX-uAg), time 90.3 s.** A B&W portrait with red-cyan fringing at the edges. Look at the chromatic offset on a treated still. Rule ids: R-LOOK-09.
- **Grover trailer opening (video id PjSFlFqxyGc), time 40.50-40.94.** The guest, then a warm orange to magenta-plum leak from the left, a white-out and a cool edge as the next card arrives. Look at the leak in order. Rule ids: R-LOOK-11.
- **McConaughey trailer opening (video id QMzxNfX-uAg), time 61.95 s.** A lens flare on a dark ground. Look at a single flare frame. Rule ids: R-LOOK-11.
- **Adesanya trailer opening (video id br5jH40svQ4), time 9.4-12.15 s.** A dark crowd shot, a blue-cast arena crowd, a back-of-head tunnel shot and a shrunk window. Look at one dominant blue tint on stock. Rule ids: R-LOOK-08.
- **McConaughey full episode (video id QMzxNfX-uAg), time 143 s.** The host speaking against a darker, warmer backdrop. Compare with the next frame. Rule ids: R-LOOK-03.
- **McConaughey full episode (video id QMzxNfX-uAg), time 190 s.** The host to camera in a brighter, cooler set with the four-chapter roadmap bar. Look at the difference in backdrop brightness against the previous frame. Rule ids: R-LOOK-03.
- **Tomlinson trailer opening (video id lylGyddTiGg), time 14.7-21.** A second person fades up from black and out of defocus, then the guest appears beside her. Look at the deliberate soft start. Rule ids: R-LOOK-13.
- **Zelenskyy trailer opening (video id 5x9dkYIRb58), time 13.8 s.** The host with eyes closed on the black set, with the guest's words "it's a huge terrifying pain" on his chest and the red word blurring in. An older note called this frame a guest wide; it shows the host. Look at the black-void set and the text kept off the face. Rule ids: R-LOOK-01, R-CAP-06.

## Gaps
- DOAC's real grade is unknown: it needs the source files or a 4K download with a waveform and vectorscope. Today only 720p stills judge it. Craft default [C]: grade by eye to your own set and report.
- Whether any of the eight openings carries AI footage is unchecked; the AI grade rules are the insider's, with no values.
- No value exists for the "perfect imperfection" (blur size, focus-pull time, Dutch-angle degrees, virtual-pan travel); only Tomlinson's reveal of roughly 4 s is measured.
- DOAC's actual plug-ins are unconfirmed; the insider names only Adobe Creative Cloud, an AI voice service and music libraries.
- Whether the darker host-message grade and the single-grade body are series rules needs a second full episode.
- The native frame rate of current DOAC trailers is unknown (the measured openings are 25 fps, Zelenskyy 24 fps; 3v4N notes a 29.97 fps original).

Previous: [10-sound](10-sound.md) | Next: [12-full-episode](12-full-episode.md)
