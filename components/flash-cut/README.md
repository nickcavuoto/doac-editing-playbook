---
title: flash-cut
summary: A full-frame white flash at a name reveal or section pivot - 0.04-0.16 s at full, a squared 0.6 s decay for a name flash - with the measured luma numbers and presets for a white-out, a single white frame and the warm orange flash cut.
status: tested (rendered with headless Chrome on a synthetic plate; four times and two variants previewed)
rules: R-GFX-33, R-GFX-16, R-GFX-34, R-GFX-10, R-TRL-22
tier: A for the flash length, decay and use at a name reveal (measured in McConaughey, Tomlinson, Zelenskyy, Grover; absent in Greene, Hart, Pearlman, Adesanya); audio side inferred from level; tint and the pivot decay are craft defaults (C)
---

# flash-cut

**Use when:** the guest's name lands on a card, or the piece pivots to a new section (R-GFX-33, tier A); a 2024-26 name card lands on a flash or whip AND a sound hit (R-GFX-16, R-TRL-22). **Do not use:** on every cut (hard cuts are the default, R-GFX-52), in a trailer that has no name card or pivot (it is absent from Greene, Hart, Pearlman and Adesanya), or in a train of more than three flashes in one second (photosensitive-viewer risk, craft default C).

## What it draws
A flat colour layer over the whole frame. Its alpha is a pure function of time:

`alpha(t) = peak` for the first `hold` seconds of each flash, then `peak * (1 - (t - hold) / decay)^2` over `decay` seconds.

`hold` is snapped to whole frames (1-4 frames at 25 fps = 0.04-0.16 s). `times` lists the start of each flash, in seconds from the start of the overlay.

| kind | hold | decay | peak alpha | measured on | tier |
|---|---|---|---|---|---|
| `name` | 0.08 s | 0.6 s | 0.80 | McConaughey 24.12, 24.80, 25.40 s (three flashes on the spoken name; gaps 0.68 and 0.60 s) | A |
| `pivot` | 0.08 s | 0.3 s | 0.80 | section pivots: McConaughey white-out 89.96, Tomlinson 21.16, 22.96, 24.16, 58.56, 59.36, 60.12 and 95.84 s; the 0.3 s decay is a craft default | A (use), C (decay) |
| `white-out` | 0.08 s | 0.12 s | 1.00 | Grover 40.80-40.88 s | A |
| `white-frame` | 0.04 s (one frame) | 0.04 s | 1.00 | Zelenskyy white frame 37.42 s | A |
| `orange-cut` | 0.16 s | 0.08 s | 0.95, tint about `#FFAA64` | Zelenskyy 23.71-23.88 s (an orange flash cut, luma 184; 0.17 s measured) | A on the event, C on the hex |

### Light-flash luma numbers (measured)
| source | frame | luma (0-255) |
|---|---|---|
| McConaughey | name flashes at 24.12, 24.80, 25.40 s | 211, 222, 216 (decay about 0.6 s) |
| McConaughey and others | flash and white-out frames sampled on the decay (R-GFX-33) | 193 falling to 126 |
| Zelenskyy | orange flash cut 23.71-23.88 s | 184 |

Convert between alpha and luma with `luma = bg + alpha * (255 - bg)`. Interview footage in the measured set averaged luma 67-69, so `peak: 0.80` gives about 218, inside the measured 211-222; the 193 sample needs alpha about 0.67 and 126 sits near alpha 0.31 (about 0.22 s into the decay of a 0.8 flash). `readout: true` prints the alpha and the luma it gives on footage of `footageLuma` in the preview (preview aid only). For orange, mix with the tint's luma (about 187) instead of 255.

Reference frames (look them up; no frame ships with this repo): mcconaughey-QMzxNfX-uAg at 24.12, 24.80 and 25.40 s; tomlinson-lylGyddTiGg at 21.16 s; zelenskyy-5x9dkYIRb58 at 23.71-23.88 s and 37.42 s; grover-PjSFlFqxyGc at 40.80-40.88 s.

## Build it in an NLE
1. Put a white (or `#FFAA64`) solid on the top track over the cut.
2. Opacity keyframes for one `name` flash at 25 fps: 80% on the first frame, hold 2 frames, then 56% at +0.15 s of decay, 25% at +0.30 s, 6% at +0.45 s, 0% at +0.60 s (the squared curve; a linear fade is acceptable).
3. Cut the picture UNDER the flash, not before it: the flash hides the cut.
4. Put a low-frequency hit on the first frame of the flash after a drop in level (R-GFX-16, R-TRL-22; the audio side is inferred from level, not heard). Set `hit: true` once you have.
5. Say the name within 2 s of the card (R-TRL-21; see `name-ident-card`).

## Props
See `props.schema.json`; start from `sample.props.json` (three name flashes with the sound hit flagged). Variants in `variants/`: `orange-cut.props.json`, `white-out.props.json`. Times are seconds from the overlay start.

## Render
```bash
python3 components/_lib/render.py flash-cut --t 0.06 --out out/flash.png                       # first flash, at full
python3 components/_lib/render.py flash-cut --props my.json --size 1920x1080 --transparent --sequence 0:2 --fps 25 --outdir out/seq   # alpha frames; set "plate":"none", "readout":false
```

## QA hooks (checked by qa/check_design.py)
- FAIL: `hold` outside 0.04-0.16 s (0.17 for `orange-cut`); `name` decay outside 0.2-1.5 s; any decay over 1.5 s; `peak` under 0.5; flash times not increasing or empty; unknown `kind`.
- WARN: `hold` not a whole number of frames at the render fps; `name` decay outside 0.45-0.75 s; `peak` under 0.65 for `name` and `pivot` (measured luma 193-222); name flashes closer than 0.4 s (measured gaps 0.6-0.7 s); a flash time outside the overlay span; more than three flashes inside one second; overlay ends before the last flash has held; `name` without `hit: true` (R-GFX-16); `readout` left on.
- Sample props carry no FAIL (one WARN: the readout aid).

## Not encoded
Where the sound hit sits and its level are inferred from RMS and not heard (R-TRL-22). The flash-montage burst of 0.04-0.48 s clips (R-GFX-43) is an editing pattern, not an overlay.
