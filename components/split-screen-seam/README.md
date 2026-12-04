---
title: split-screen-seam
summary: The thin glowing white vertical line between the two halves of a split screen that shows two people acting or reacting at once.
status: tested (rendered with headless Chrome on a synthetic plate; sample, grow entrance and an offset seam previewed)
rules: R-GFX-32, R-GFX-08, R-CAP-38
tier: A for the use and the glowing white seam (Zelenskyy, Pearlman, Tomlinson, plus an insider statement); seam width, glow radius, offset and entrance are craft defaults (C)
---

# split-screen-seam

**Use when:** two people are acting or reacting at once and the viewer should see both: a guest and the person in their story, a host reacting beside the guest (R-GFX-32, tier A; the insider's reason is to show both actions and keep it authentic, DeDV #65 @0:55:00). Measured: Zelenskyy 0-1.3 s, Pearlman 11.28-12.6 s and at 77.0 s (the other person's note left, the host right), Tomlinson 17.5-21.16 s (a sister's clip and the guest). **Do not use:** to compare two things with no people reacting, or for a split held longer than about 4 s (the longest measured is 3.7 s).

## What it draws
Only the seam. The two picture halves are your clips, each cropped to its side in the NLE; the overlay is the thin glowing white vertical line between them.

- Core line: white, 2 px at 720p (craft default; the measured line is a hairline), `seamW` 1-4 px.
- Glow: three soft white shadows, radius about 14 px at 720p (`glowPx`, keep at least 6; the measured seam glows in Zelenskyy and Pearlman).
- Position: `seamX` 0.5 for two equal halves (other values are a craft default, C).
- Entrance: `cut` (the seam is there on the first frame; Zelenskyy has it from 0.0 s) or `grow` (draws from the middle outwards over `growDur`, default 0.12 s, craft default).
- `demo: true` draws two placeholder halves so the preview shows the seam in context. Never for delivery.

The split can carry the news-style amber lower third (Zelenskyy, "President ..." centred at the bottom, 0.0 to at least 1.3 s over the split): that is `lower-third-news`, allowed only in a news-style interview (R-GFX-08).

Reference frames (look them up; no frame ships with this repo): zelenskyy-5x9dkYIRb58 at 0.6 s; pearlman-4qfxHfBJ3Mw at 11.08-11.96 s; tomlinson-lylGyddTiGg at 17.5-21.16 s.

## Build it in an NLE
1. For a 16:9 master (1920x1080): put clip A on V1 and clip B on V2. Crop each to a 960x1080 half (left half from A, right half from B). Scale each clip to fill the half and slide it so the subject's face sits in the half's centre; nothing may straddle the seam.
2. Place this overlay on V3 (the seam at x = 960). Export it with alpha (`--transparent`, `plate: none`).
3. Keep the split between 1.3 and 3.7 s. Hard cut in and out (R-GFX-52) unless you choose the `grow` entrance.
4. For 9:16 stack the halves top and bottom instead and rotate the seam to horizontal (craft default; a vertical seam leaves two 540 px strips).

## Props
See `props.schema.json`; start from `sample.props.json`. Variants: `variants/grow.props.json` (grow entrance), `variants/offset-thicker.props.json` (seam at 0.42, 3 px, glow 18).

## Render
```bash
python3 components/_lib/render.py split-screen-seam --t 0.5 --out out/seam.png                  # preview with the placeholder halves
python3 components/_lib/render.py split-screen-seam --props my.json --size 1920x1080 --transparent --sequence 0:1.4 --fps 25 --outdir out/seq   # alpha frames; "plate":"none", "demo":false
```

## QA hooks (checked by qa/check_design.py)
- FAIL: `seamW` over 8 px at 720p (not thin).
- WARN: split under 0.5 s or over 4.0 s; `seamW` over 4 px; `glowPx` under 6; `seamX` more than 0.1 from 0.5; `demo` left on; no `exitT` (R-CAP-38); the seam crossing a face box in a shot it covers; `format` 9:16 (stack the halves instead).
- Sample props carry no FAIL.

## Not encoded
The cropping of the two clips (yours), and the exact seam width of the measured frames (a thin line, not a pixel value).
