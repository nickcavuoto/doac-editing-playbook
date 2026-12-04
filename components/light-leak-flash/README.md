---
title: light-leak-flash
summary: One light-leak flash that bridges a story into proof - a warm orange to magenta-plum gradient sweeping in from the left over about 0.4 s, a 0.08 s white-out, then a cool cyan edge as the next card settles.
status: tested (rendered with headless Chrome on a synthetic plate; five times previewed)
rules: R-GFX-34, R-GFX-33, R-GFX-52, R-GFX-53
tier: B (measured in one 2022 clip; none in the six 2024-26 openings); colours are estimates read from a compressed frame (C)
---

# light-leak-flash

**Use when:** a story ends and the next beat is proof (a card, a film-strip of stills, a stat) and you want one bridging flash (R-GFX-34, tier B). Measured once: Grover 40.50-40.94 s (the file span 40.56-40.94 s is 0.38 s; white-out 40.80-40.88 s; film-strip stills after it). **Do not use:** more than once per piece, or as a house transition (hard cuts are the default, R-GFX-52; transitions are fast and smooth so they read as part of the scene, R-GFX-53, tier B outside hearsay). It is the 2022 look: McConaughey has three lens-flare frames (61.88, 78.4, 90.04 s) but no leak, and none of the six 2024-26 openings carries one.

## What it draws
Timeline in seconds from the overlay start (defaults match the measured clip):

| time | event | rule |
|---|---|---|
| 0 - 0.24 | a warm gradient enters from the LEFT edge and sweeps right: orange about `#F0A060` at the source, rose, then magenta-plum about `#703060` at the trailing edge; a soft orange bloom sits at the left | R-GFX-34 |
| 0.24 - 0.32 | white-out, 0.08 s, full frame (R-GFX-33 allows 0.04-0.16 s) | R-GFX-34, R-GFX-33 |
| 0.32 - 0.38 | the residual warm leak fades out (leak total `duration` 0.38 s, about 0.4 s = 10 frames at 25 fps) | R-GFX-34 |
| 0.32 - 0.62 | a cool cyan edge (about `#40E8F0`) glows along the left frame edge and decays over `cyanDur` 0.3 s while the next card settles | R-GFX-34 |

Colours are estimates read from one compressed frame, tier C. The warm layer uses `mix-blend-mode: screen` (set `blend` to change it); composite it in Screen or Add in your NLE.

Reference frame (look it up; no frame ships with this repo): grover-PjSFlFqxyGc at 40.50-40.94 s (frame sequence of the flash and the cyan edge).

## Build it in an NLE
1. Export the overlay with alpha for 0.62 s (`--sequence 0:0.62`), or build the gradient as a solid with a left-to-right mask wipe.
2. Place it over the end of the story shot and the first frames of the proof card; set the blend mode to Screen or Add.
3. Put the white-out frame on the cut (the cut hides under the white).
4. Add a low-frequency hit or riser on the sweep (see the sound chapter; level inferred, not heard).

## Props
See `props.schema.json`; start from `sample.props.json`. `duration`, `whiteAt`, `whiteDur`, `cyanEdge`, `cyanDur`, `blend`.

## Render
```bash
python3 components/_lib/render.py light-leak-flash --t 0.12 --out out/leak.png
python3 components/_lib/render.py light-leak-flash --props my.json --size 1920x1080 --transparent --sequence 0:0.62 --fps 25 --outdir out/seq   # alpha frames; "plate":"none"
```

## QA hooks (checked by qa/check_design.py)
- FAIL: `duration` under 0.2 s or over 0.8 s; `whiteDur` outside 0.04-0.16 s; the white-out not ending inside the leak.
- WARN: `duration` outside 0.3-0.5 s; `whiteDur` not near 0.08 s; white-out earlier than half the leak; `cyanEdge` off; overlay span shorter than the cyan tail; era `current` (measured in a 2022 clip only).
- Sample props carry no FAIL.

## Not encoded
"One light-leak flash per piece" is a plan-level rule: `check.py` sees one overlay at a time, so count leaks in your plan. Light-leak and strobe in 2024-26 are not seen: more clips are needed (open gap).
