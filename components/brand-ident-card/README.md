---
title: brand-ident-card
summary: The 2026 brand card after the trailer's black - an empty studio, a glowing white show word that fades in blur to sharp over three seconds, and a tiny tagline below.
status: tested (rendered with headless Chrome; three keyframes previewed)
rules: R-GFX-05, R-TRL-59, R-GFX-06
tier: B (measured in one clip; absent in the other five 2024-26 openings measured)
---

# brand-ident-card

**Use when:** you want a brand card after the black that closes a 2024-26 trailer, before the host speaks (R-GFX-05, R-TRL-59). It appeared in one of six measured 2024-26 openings, an interpreted interview; in the other five the host speaks straight after the black. **Do not use:** as the first image of a trailer (the first frame is the guest, R-GFX-06, R-TRL-05) or with the 2022 bumper (use `bumper-2022` for that era, legacy only).

## What it draws
| element | what | measured |
|---|---|---|
| studio | Empty studio with two chairs and a lit round table (an original placeholder is drawn when `studio` is true; in a real edit use your own plate) | R-GFX-05 |
| word | Glowing white show word, fading in blur to sharp. The measured size was not recorded: 10% of frame height cap height is a craft default (C) | R-GFX-05 |
| tagline | Tiny tagline below the word (placeholder `A SHOW BY YOU`) | R-GFX-05 |

Timeline, in seconds relative to the empty-studio frame (the source clip's absolute times in brackets):

| t | state | source |
|---|---|---|
| 0.0 | empty studio, no word; an audio hit about here | 124.0 s (hit about 124.0 s) |
| +1.0 | word visible, blurred | 125.0 s |
| +3.0 | word sharp | 127.0 s |
| +3.6 | card ends | the card ran 123.92-127.58 s, 3.66 s |

Between 0 and +1.0 the word rises from nothing to the blurred state; between +1.0 and +3.0 it resolves to sharp (smoothstep curves are a craft default). The tagline follows the word's opacity.

Reference frame (look it up; no frame ships with this repo): Zele at 125.0 s and 127.0 s.

## Props
See `props.schema.json`; start from `sample.props.json`. Times are seconds from the card's first frame; the three keyframes are exposed as `emptyT`, `blurT`, `sharpT`. Placeholders only: `YOUR SHOW`, `A SHOW BY YOU`.

## Render
```bash
python3 components/_lib/render.py brand-ident-card --t 3.2 --out out/brand-card.png
python3 components/_lib/render.py brand-ident-card --props my.json --size 1920x1080 --transparent --sequence 0:3.6 --outdir out/seq   # alpha word and tagline (studio:false, plate:"none")
```

## QA hooks (checked by qa/check_design.py)
- FAIL: keyframes not in the order empty < blurred < sharp; word not sharp before the card ends.
- WARN: empty to blurred outside 0.7-1.3 s; blurred to sharp outside 1.6-2.4 s; card outside 3.0-4.5 s; always a reminder that this is one clip; no audio hit flagged; no tagline; no black shot ending where the card starts (when shots are supplied); legacy era.
- Sample props carry no FAIL.
