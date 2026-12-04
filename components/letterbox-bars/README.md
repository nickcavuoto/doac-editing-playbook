---
title: letterbox-bars
summary: Cinema bars for an actor or performer only - the 2.13:1 thesis letterbox that closes over 1.3 s, holds and opens for good, the 2.76:1 ident window, and the shrunk-window pulse.
status: tested (rendered with headless Chrome on a synthetic plate; every variant previewed)
rules: R-GFX-27, R-GFX-28, R-GFX-29, R-GFX-30, R-GFX-31
tier: A for "actor or performer only" (R-GFX-27, R-GFX-30); B for the three variants (each measured in one clip)
---

# letterbox-bars

**Use when:** the guest is an actor or performer and the trailer wants a cinematic hook (R-GFX-27: letterbox appears in 2 of 8 measured openings, both Hollywood actors, and in none of the other six). **Do not use:** for any other guest. `check.py` FAILs if `ctx.performer` is false (R-GFX-30). Do not quote 2.39:1: DOAC measured 2.13:1 and 2.76:1. Do not let the bars return once they have opened.

## What it draws
Opaque black bars (`ink_black`) over a transparent middle; the picture is yours. All sizes below are at 720p and scale with the frame.

| variant | rule | what happens | numbers | tier |
|---|---|---|---|---|
| `thesis` | R-GFX-28 | Thesis hook letterbox. Bars close in from t = 0, hold, then open gradually and never return. Bars open while the name flashes run (see `name-ident-card`). | 2.13:1, 60 px bars top and bottom (picture 1280x600; 8.33% of height each, 90 px at 1080p, 180 px at 2160p). Closing: 1 row of 180 at 0.0 s, 15 at 1.32 s (1.3 s, drawn linear). Hold to 23.48 s. Opening over 23.48-26.2 s: 14 rows at 23.56, 12 at 24.0, 9 at 24.8, 6 at 25.4, 0 at 26.2. In the code the opening is those five measured points joined by straight lines and stretched by `openDur / 2.72` | B (one clip) |
| `ident-window` | R-GFX-29 | A 2.76:1 window held for the ident only, hard on and hard off. The same window can carry the cinemascope name card (`name-ident-card`, variant `cinemascope`). | 1280x464 centred at 720p (bars 128 px each), 35.76-38.4 s (2.64 s). Other strips at about 2.4-2.8:1 are used only to carry text in the black bands (measured: 952x442 at 63.9 s, 1090x432 at 79.8 s, 1228x444 at 84.3 s) | B (one clip) |
| `pulse` | R-GFX-31 | A shrunk window with a black border, flashed on the beat in an entrance montage; it is a pulse, not letterbox bars. | About 81% x 64% of the frame (about 2.2:1), roughly once per second. Measured in the 2022 clip at 8.1-9.0 s (held), 9.88, 10.08-10.16, 10.88-11.0, 11.15, 12.15 (beat sync inferred, C) | B (one clip) |

Reference frames (look them up; no frame ships with this repo): `thesis` McCo at 7.00 s (60 px bars) and 25.60 s (bars nearly open); `ident-window` Hart at 3.9-36.5 s (the ident, subject in front of the letters); `pulse` Ades at 9.88-10.32 s (full frame versus shrunk window).

Craft notes (C, not DOAC evidence): the insider says the bars open back to the full frame because viewers will not watch long in that style (single witness). Hart's black margins on host close-ups are shifted framing, not bars: do not copy them as bars. When you read crops from a video to learn what a producer did, check the reading against dark frames before calling a bar (R-GFX-30).

## Props
See `props.schema.json`; start from `sample.props.json` (the thesis letterbox) or `variants/*.props.json` (ident window, pulse). Times are seconds from the overlay's first frame. `openAt` is the hold's end: set it to the ident cut.

## Render
```bash
python3 components/_lib/render.py letterbox-bars --t 10 --out out/bars.png                       # thesis letterbox, held
python3 components/_lib/render.py letterbox-bars --props components/letterbox-bars/variants/pulse.props.json --t 2 --out out/pulse.png
python3 components/_lib/render.py letterbox-bars --size 1920x1080 --transparent --sequence 0:26.2 --outdir out/seq   # alpha frames (set "plate":"none")
```
A cheaper build in an editor: two black bars, or a crop, keyframed from 0 to full over 1.3 s (craft default, C).

## QA hooks (checked by qa/check_design.py)
- FAIL: `ctx.performer` is false (R-GFX-30); thesis ratio further than 0.1 from 2.13 (R-GFX-28); bars set to return (`reopen`); `openAt` not after the close; ident-window ratio outside 2.4-2.8 (R-GFX-29); unknown variant.
- WARN: `closeDur` outside 1.0-1.6 s; `openDur` outside 2.0-3.5 s; no `openAt`; overlay ends before the bars finish opening; ident window held outside 1.4-3.7 s; window not about 81% x 64% (pulse); more than two pulses per second; letterbox used in a 2022-era plan; `props.duration` different from the overlay span.
- Sample props carry no FAIL.
