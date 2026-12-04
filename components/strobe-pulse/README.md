---
title: strobe-pulse
summary: A strobe at an entrance or an ending - two frames alternated every 0.04-0.16 s for about 0.5 s then a hold, or single black frames every other frame flickering the end to black.
status: tested (rendered with headless Chrome on a synthetic plate; alternate and flicker-black previewed at several frames)
rules: R-GFX-42, R-TRL-57, R-GFX-31
tier: B (measured in one 2022 clip, twice); the profile artwork and the photosensitivity notes are craft defaults (C)
---

# strobe-pulse

**Use when:** you are building the legacy 2022 look: an entrance that alternates the guest's face with a dark profile, or a finished-statement ending that flickers to black (R-GFX-42, R-TRL-57). Measured in Adesanya only: 12.20-12.72 s (face against a dark profile) and the end 65.52-66.04 s (single black frames), black to 67.56 s. **Do not use:** in a 2024-26 opening (strobe and light leak are not seen in the six openings measured), or with a large white or saturated frame B (see the safety note).

## What it draws
Frame A is always YOUR footage (nothing is drawn on it); the component draws frame B, or black.

| variant | behaviour | measured |
|---|---|---|
| `alternate` | for `burst` = 0.52 s the picture alternates between your footage and a drawn frame B every `interval` seconds (default 0.08 = 2 frames at 25 fps; allowed 0.04-0.16 = 1-4 frames), starting on `startOn`; then it holds on `holdOn` (default A) | Adesanya 12.20-12.72 s (0.52 s) |
| `flicker-black` | for `burst` = 0.52 s a single black frame on every other frame; then solid black for `blackHold` = 1.52 s | Adesanya end 65.52-66.04 s (0.52 s), black to 67.56 s (1.52 s) |

`frameB`: `profile` (a dark side profile on black with a thin warm rim light; original artwork, the measured frame B), `black`, or `white` (craft default; avoid, see the safety note). `interval` is snapped to whole frames at the render fps.

Reference frames (look them up; no frame ships with this repo): adesanya-br5jH40svQ4 at 12.20-12.64 s and 65.5-66.2 s.

## Safety note (craft default, C)
Alternating every 0.04-0.16 s is 6-25 changes per second, above the common broadcast guideline of no more than three flashes in any one second (for example ITU-R BT.1702 and similar national guidance for photosensitive viewers). The measured strobe lasts about 0.5 s; keep to that, prefer a dark frame B to a white one, and run a flash analyser on the finished cut before delivery. `check.py` always prints this warning.

## Build it in an NLE
1. `alternate`: put the face clip (A) and the profile still (B) on two tracks and cut between them every 1-4 frames for about 0.5 s (12-13 frames at 25 fps), ending on A. Or export this overlay with alpha and lay it over A.
2. `flicker-black`: over the last 13 frames of the final shot, blank every second frame to black, then hold black for about 1.5 s before the host's line (the 2022 format hands to "without further ado" after 1.5 s of black, R-TRL-57).
3. Add a hit on the first frame of the burst and let the audio fall out with the picture (craft default).

## Props
See `props.schema.json`; start from `sample.props.json`. Variant: `variants/flicker-black.props.json`.

## Render
```bash
python3 components/_lib/render.py strobe-pulse --t 0.02 --out out/strobe-b.png        # a frame B moment
python3 components/_lib/render.py strobe-pulse --props my.json --size 1920x1080 --transparent --sequence 0:0.8 --fps 25 --outdir out/seq   # alpha frames; "plate":"none"
```
Render at your project's frame rate so the alternation lands on whole frames.

## QA hooks (checked by qa/check_design.py)
- FAIL: `burst` under 0.2 s or over 1.5 s; `interval` outside 0.04-0.16 s; `blackHold` under 0.2 s or over 3 s; unknown variant.
- WARN: `burst` outside 0.3-0.8 s; `interval` not a whole number of frames; fewer than 4 alternations; `frameB: white`; overlay span shorter than the burst or the black hold; `blackHold` outside 0.9-2.0 s; era `current` (2022 clip only; R-TRL-57 finished-statement ending belongs to 2022); always: the three-flashes-per-second note.
- Sample props carry no FAIL.

## Not encoded
The window-pulse (a shrunk window flashed on the beat, 0.04-0.28 s) is `letterbox-bars` variant `pulse` (R-GFX-31). The flash-montage burst is an editing pattern (R-GFX-43).
