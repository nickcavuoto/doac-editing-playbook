---
title: neon-icon-overlay
summary: A neon outline icon (a dollar bill, a couple with a heart; plus a house and a clock in the same style) over a defocused guest to picture an everyday stake, 1.0-1.25 s each, hard cut in and out.
status: tested (rendered with headless Chrome on a synthetic plate; sample and a second set previewed)
rules: R-GFX-48, R-GFX-47, R-BRL-11
tier: B (measured in one clip); icon drawings, glow recipe, turn-on flicker and size are craft defaults (C); colours are estimates from one frame (C)
---

# neon-icon-overlay

**Use when:** the guest names an everyday stake (money, a relationship, a home, time) and a single outline icon can picture the word for about a second (R-GFX-48, tier B; measured Pearlman 80.6-83.35 s: a dollar bill and a couple with a heart over a defocused guest). **Do not use:** to decorate a line that has no spoken word to picture (R-GFX-47: show a designed graphic only when it pictures the spoken word, and allow one full-graphic rhythm break at most), or as a run of more than three icons.

## What it draws
| element | spec | rule | tier |
|---|---|---|---|
| icon | outline only, original inline SVG: `dollar-bill` and `couple-heart` (the two measured), `house` and `clock` (craft-default extras in the same style) | R-GFX-48 | B (C for extras) |
| neon look | four stacked strokes: a wide blurred glow, a mid glow, a coloured line (5.5 px at 720p), a pale core line (2.2 px) | R-GFX-48 | C |
| colour | `lime` about `#C8FF20`, `magenta` about `#E070F0` (estimates read from one clip; not design tokens) | R-GFX-48 | B (estimate) |
| timing | each icon holds 1.0-1.25 s and hard-cuts in and out; the sample runs two icons in 2.75 s (1.25 s, a 0.25 s gap, 1.25 s), the measured total | R-GFX-48 | B |
| turn-on | a 0.16 s neon flicker (6 frames) on entry; set `flicker: false` for a clean cut | craft default | C |
| size and place | 34% of frame height, frame centre by default (`size`, `x`, `y`) | craft default | C |
| defocus | `defocus: true` blurs (10 px at 720p) and dims what is behind the icons for the whole run: the guest stays defocused so the icon is the sharp thing | R-BRL-11 | A |

`defocus` uses a CSS backdrop filter: it works in a browser render and does nothing in an NLE. In an NLE, blur the guest clip itself (about 10 px at 720p, craft default) for the length of the icons, and fade it in and out over about 0.12 s.

Reference frame (look it up; no frame ships with this repo): pearlman-4qfxHfBJ3Mw at 80.6-83.35 s.

## Props
See `props.schema.json`; start from `sample.props.json`. `icons` is an array of `{ icon, t, dur, tone, spoken, x, y, size }`: `t` is the spoken word's time in seconds from the overlay start; `spoken` records the word each icon pictures (checked, R-GFX-47). Variant: `variants/home-and-time.props.json` (house and clock, 1.1 s each, icons on the right with the guest left).

## Render
```bash
python3 components/_lib/render.py neon-icon-overlay --t 0.6 --out out/neon.png
python3 components/_lib/render.py neon-icon-overlay --props my.json --size 1920x1080 --transparent --sequence 0:2.75 --fps 25 --outdir out/seq   # alpha frames; "plate":"none", "defocus":false
```

## QA hooks (checked by qa/check_design.py)
- FAIL: more than 4 icons; an icon held under 0.6 s or over 2.0 s; unknown icon.
- WARN: more than 3 icons; a hold outside 0.9-1.4 s (measured 1.0-1.25 s); icons overlapping in time; an icon ending after the overlay span; `spoken` missing (R-GFX-47); `house` or `clock` (not measured); an icon near the frame edge; a run longer than 4 s; `size` under 0.2; `defocus` on (preview aid; blur the guest in the NLE) or off (make sure the guest is blurred, R-BRL-11); `showSpoken` left on.
- Sample props carry no FAIL (one WARN: the defocus aid).

## Not encoded
The full-graphic rhythm break (3-5 s, no person) and the kaleidoscope typography in the same clip (R-GFX-47) are separate designs.
