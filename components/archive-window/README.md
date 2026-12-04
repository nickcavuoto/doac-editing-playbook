---
title: archive-window
summary: Old footage framed in a soft-edged, about 4:3 window (920 x 672 px at 720p) on black with dust and film-gate marks, brought in with a blur-resolve and bridged from the previous shot by a short rewind or glitch.
status: tested (rendered with headless Chrome on a synthetic plate; four times previewed)
rules: R-GFX-44, R-GFX-35, R-GFX-41, R-LOOK-07, R-BRL-10, R-CAP-38
tier: B (window, dust and gate marks measured in one clip); blur-resolve entry A (R-GFX-35); bridge length, vignette, warm cast strength and corner shapes are craft defaults (C)
---

# archive-window

**Use when:** the footage is old, degraded or from a different time (home video, a VHS-like stand-up, tape) and you want it to read as archive rather than as a full-frame B-roll shot (R-GFX-44, R-LOOK-07: treat archive as degraded media: soft-edged window, dust and gate marks, B&W or tinted for documentary evidence, sharpening toward the present). Measured: Hart 48.68-52.8 s (4.12 s) and 66.0 s; Zelenskyy uses soft-edged windows beside the silent guest at 2.9-5.0 s (R-BRL-10). **Do not use:** for live interview footage, or for modern footage you want to look modern.

## What it draws
Everything except the picture. The archive clip is yours: place it under this overlay and the overlay frames it.

| layer | spec | rule | tier |
|---|---|---|---|
| surround | solid `#050505` black everywhere outside the window | R-GFX-44 | B |
| window | about 920 x 672 px at 720p (ratio 1.37, "4:3-ish"), centred by default, edge feathered over `feather` = 46 px (soft, not a crisp rectangle); `cx` / `cy` move it for a window beside the guest | R-GFX-44 | B |
| entrance | blur-resolve: 8 px blur at 720p resolves over `blurFrames` frames (default 8; 4-12, or 15-20 for a quiet opener); dust and surround fade in with it | R-GFX-35, R-CAP-35 | A |
| warm cast | a light orange tint inside the window (more saturated and warm, with film-gate softness) | R-LOOK-07 | A (look), C (strength) |
| vignette and grain | dark inner edge, film grain at low opacity | R-LOOK-07 | C |
| dust | specks, hairs and vertical scratches, a new pattern every 2 frames | R-GFX-44 | B |
| gate marks | the window weaves 1-2 px per frame, a frame line at the bottom edge, frame-to-frame exposure flicker, dark rounded corners | R-GFX-44 | B |
| bridge | `rewind` or `glitch`: horizontal tear strips with red/cyan fringes and a rolling tracking band over the first `bridgeDur` = 0.28 s (craft default; for the full REWIND bridge add `glitch-rewind`) | R-GFX-44, R-GFX-41 | B |

The bridge length and the blur-through behind the window are not measured separately: treat them as craft defaults (C).

Reference frames (look them up; no frame ships with this repo): hart-5sCGZAcXKWg at 48.68-52.8 s and 66.0 s; zelenskyy-5x9dkYIRb58 at 3.0 s (soft-edged archive window behind the silent guest).

## Build it in an NLE
1. Put the archive clip on V1 and this overlay (alpha PNG sequence or a rendered ProRes 4444) on V2 for the whole `duration` (about 4.1 s).
2. Footage steps (the overlay cannot do these): blur the archive clip 8 px at 720p (12 px at 1080p) at its first frame and resolve to 0 over 4-12 frames (R-GFX-35); add a slow zoom of about 3% over the clip; grade it warmer and more saturated, and for documentary evidence B&W with a green or yellow tint (R-LOOK-07); let later archive shots sharpen toward the present.
3. Put the previous shot's last frames through the bridge: `bridge: rewind` here, or `glitch-rewind` on the previous shot for a full REWIND (R-GFX-41).
4. Hard cut out at `exitT`.

`footageBlur: true` also blurs whatever is behind the window in a browser render (CSS backdrop filter); it is a preview aid and does nothing in an NLE.

## Props
See `props.schema.json`; start from `sample.props.json` (the measured 4.12 s). Key props: `winW`, `winH`, `cx`, `cy`, `feather`, `entry`, `blurFrames`, `bridge`, `bridgeDur`, `dust`, `gate`, `grain`, `warm`, `duration`, `exitT`.

## Render
```bash
python3 components/_lib/render.py archive-window --t 2.0 --out out/archive.png
python3 components/_lib/render.py archive-window --props my.json --size 1920x1080 --transparent --sequence 0:4.12 --fps 25 --outdir out/seq   # alpha frames; "plate":"none", "footageBlur":false
```

## QA hooks (checked by qa/check_design.py)
- FAIL: window ratio under 1.0 or over 2.0; held under 1.0 s or over 8.0 s; `blurFrames` outside 4-20 (R-GFX-35).
- WARN: ratio outside 1.2-1.5; a centred window outside 800-1040 x 600-700 px at 720p; `feather` under 20 px; dust or gate marks off (they go together); held outside 2.0-6.5 s (measured 4.12 s); `blurFrames` over 12; `bridge: none`; `bridgeDur` over 1.0 s; no `exitT`; the window on a guest or host shot (archive only).
- Sample props carry no FAIL and no WARN.

## Not encoded
Zelenskyy's translucent ghost of the guest at 84.33 s (R-GFX-44 note) and the slim-column clip wall (R-GFX-45) are separate effects.
