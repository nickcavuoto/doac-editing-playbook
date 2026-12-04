---
title: glitch-rewind
summary: The overlay-only half of a degraded-media glitch - "REWIND" text with an RGB split, scan lines and marks, a rolling tracking band and tear strips - plus the list of what you must do to the footage itself (pixel shift, curved warp, RGB split, pixelation).
status: tested (rendered with headless Chrome on a synthetic plate; sample, warp and rgb-split variants previewed)
rules: R-GFX-41, R-LOOK-07, R-BRL-10, R-GFX-44
tier: A for the effect family (Hart, Grover, Greene measured; insider DeDV #87 @1:12:09); the rewind look is measured in one clip (Hart only); every px, colour and timing of the overlay is a craft default (C) except the measured lengths below
---

# glitch-rewind

**Use when:** the footage is old or digital and you need a glitch or rewind bridge: into archive (pair with `archive-window`), out of a memory, or on a "let's rewind" line (R-GFX-41, R-GFX-44). **Do not use:** over live interview footage as decoration, or more than once per piece (the rewind look is measured in Hart only).

## What this overlay draws (and what it does not)
This component is the OVERLAY half. A web overlay cannot move the pixels of the picture under it, so the picture effects are YOURS to do on the footage clip in your NLE.

| drawn here | rule |
|---|---|
| `REWIND` text with a rewind icon, white core, red/cyan RGB split of `split` = 5 px at 720p, jitter and flicker (JetBrains Mono, top-left, about 9% of frame height; craft default) | R-GFX-41 |
| scan lines (a dark row every 3 px at 720p) and scan marks (thin bright and dark tear strips with red/cyan fringes) | R-GFX-41 |
| a rolling tracking band with noise | R-GFX-41 |
| wavy warp lines: a hint of the curve you apply to the footage | R-GFX-41 |
| for `rgb-split`: red and cyan edge fringes | R-GFX-41 |

| NOT drawn: do this to the footage in your NLE (the numbers are craft-default starting points, C) | measured | tier of the effect |
|---|---|---|
| pixel shift: displace random horizontal strips (8-60 px tall at 720p) sideways by up to about 10% of the width, a new pattern every frame | Hart 40.04-41.7 s (1.66 s) | A |
| curved warp: bend the picture with a wave or bulge for the same span | Hart 40.04-41.7 s | A |
| RGB split: offset the red and blue channels horizontally 4-12 px at 720p (about 6-18 px at 1080p) | Grover 20.9-21.1 s (0.2 s) | A |
| chromatic aberration: a smaller channel offset toward the frame edges | Greene 4.0 s and 81.56 s | A |
| slight pixelation: a mosaic of about 6-10 px blocks at low strength | Hart (R-GFX-41 wording) | A |
| reversed or scrubbed playback of the clip to sell the rewind | Hart REWIND gate 48.68-52.8 s ("implies a reversed or scrubbed clip (?)": unconfirmed) | C |

Generic effect names differ in each editor (displace or offset, wave warp or bulge, channel shift or chromatic aberration, mosaic); use whatever your editor calls them. The settings above are starting points, not DOAC's.

## Variants
| variant | default length | look | measured |
|---|---|---|---|
| `rewind` | 1.4 s | tears, tracking band, scan lines and `REWIND` text from `textAt` 0.3 s | Hart: finger on REWIND at 48.68 s, REWIND glitch text at 50.08 s (1.4 s apart), then the archive window 48.68-52.8 s |
| `warp` | 1.66 s | heavier tears and wavy lines, no text | Hart 40.04-41.7 s: warp and pixel shift |
| `rgb-split` | 0.2 s | red and cyan edge fringes and a few tears | Grover 20.9-21.1 s |

A pattern is held for `holdFrames` frames (default 1: a new pattern every frame). The effect hard-cuts out at `duration`; nothing is drawn after it. List the footage effects you applied in `footageFx` so `check.py` stops warning that the picture is untouched.

Reference frames (look them up; no frame ships with this repo): hart-5sCGZAcXKWg at 40.04-41.7 s, 48.68 s and 50.08 s; grover-PjSFlFqxyGc at 20.9-21.1 s; greene-yrwSOMFZvHY at 4.0 s.

## Props
See `props.schema.json`; start from `sample.props.json`. Variants in `variants/`: `warp.props.json`, `rgb-split.props.json`. Key props: `variant`, `duration`, `text`, `textAt`, `textSize`, `pos`, `intensity`, `holdFrames`, `split`, `scan`, `tear`, `tracking`, `footageFx`.

## Render
```bash
python3 components/_lib/render.py glitch-rewind --t 0.6 --out out/rewind.png
python3 components/_lib/render.py glitch-rewind --props my.json --size 1920x1080 --transparent --sequence 0:1.4 --fps 25 --outdir out/seq   # alpha frames; "plate":"none"
```
Render at your project's frame rate (`--fps`) so the one-frame patterns line up with the footage.

## QA hooks (checked by qa/check_design.py)
- FAIL: more than 5 s of glitch; `textAt` after the end of the rewind variant; unknown variant.
- WARN: `duration` different from the overlay span; length outside the measured range (`rewind` 0.6-3.0 s, `warp` 0.8-2.5 s, `rgb-split` 0.1-0.4 s); text other than `REWIND` on the rewind variant, or text on another variant; footage effects missing from `footageFx`; the glitch over a live guest or host shot; `intensity` over 0.95; patterns held over 2 frames in a burst under 0.5 s; bright every-frame patterns for over 1 s (photosensitive-viewer guidance, craft default C).
- Sample props carry no FAIL (one photosensitivity WARN).

## Not encoded
The finger-on-REWIND shot (it is footage). VHS on-screen-display details beyond the word (counter, tracking label): not measured.
