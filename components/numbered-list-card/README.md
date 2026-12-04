---
title: numbered-list-card
summary: The one-second "NO.3" card - white Didone-style serif over the host, under blurred sans lead-in words - for the single list item that matters; the default is no card.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-GFX-19, R-GFX-20, R-BRL-11, R-CAP-14, R-CAP-35
tier: B (R-GFX-19, measured in one clip); the default "no card" is A (R-GFX-20, measured across the sample)
---

# numbered-list-card

**Default: do not use it.** No list or number card is the default; carry numbers as large caption words (R-GFX-20, A). The sample of eight openings shows exactly one number card, a single "NO.3". Earlier analysis that claimed a card for every number was wrong and was corrected (R-GFX-19): there is no NO.1, NO.2 or NO.4 card in the sampled stretches, and the "4" at 70.88 s is the first digit of a typed figure.

**Use when:** the guest gives a numbered list, one item of it matters to the story, and you want a one-second beat that tells the viewer a different kind of point is coming (R-GFX-19).

**Do not use:** for every item of a list; for any number that is not a list position (use `number-display`); more than once in a plan (`check.py` warns on the second card); in a 2022-format opening.

## What it draws
- **Numeral**: `NO.` plus the number, white, in a high-contrast serif (the Didone class; the `serif` token, stand-in Instrument Serif). Default size 0.30 of frame height, centred, lightly tracked, soft shadow (R-CAP-30).
- **Lead-in words**: a short sans lowercase phrase such as "and then", **blurred** (Gaussian, 5 px at 720p in the sample, craft default 6) and laid across the foot of the numerals, so the numeral is the sharp thing. In the measured card the numeral sits under the blurred words (R-GFX-19).
- **Over the host**: the card is placed over the host shot. An optional black scrim `dim` (0-0.8) lets the card read over a busy plate (craft option, C; the measurement records none). Defocus or dim the plate (R-BRL-11).
- **Duration**: about 1 s (measured 58.5 to 59.4 s, 0.9 s, frame at 58.7 s). Entry is a one-frame pop by default; `blur-resolve` is available (Craft default, C).

## Props
See `props.schema.json`; start from `sample.props.json`.

| prop | default | meaning |
|---|---|---|
| `number` | required | list position, 1-99, drawn as `NO.3` |
| `lead` | `and then` | blurred sans words; use the connective the speaker says |
| `leadBlur` | 6 | px at 720p; 0-20 |
| `leadFrac`, `leadTop` | 0.06, 0.76 | lead-in size (frame height) and vertical position (fraction of numeral size) |
| `sizeFrac`, `topFrac` | 0.30, 0.28 | numeral size and top position, fractions of frame height |
| `dim` | 0 | scrim over the host, 0-0.8 |
| `entry`, `blurFrames` | `pop`, 6 | pop or blur-resolve |
| `inT`, `exitT` | 0, none | set `exitT` = `inT` + about 0.9 |

## Render
```bash
python3 components/_lib/render.py numbered-list-card --t 0.5 --out out/numbered.png                 # preview on a synthetic plate
python3 components/_lib/render.py numbered-list-card --props my.json --size 1920x1080 --transparent --sequence 0:0.9 --outdir out/seq   # alpha frames; set plate to none
```

## QA hooks (checked by qa/check_design.py)
- **More than one numbered list card in a plan: WARN (R-GFX-19, R-GFX-20).** The checker counts cards across the plan (it stores the ids in the shared `ctx`), so the second and later cards warn. A plan with a card for every list item is wrong by the measured default.
- On screen 0.7-1.5 s passes; outside WARN; over 2.5 s FAIL. `exitT` unset (WARN).
- Lead-in missing, blur under 3 px, or longer than 3 words (WARN). Numeral size outside 0.15-0.45 of frame height (WARN). Number above 9 (WARN).
- Over a guest shot with no `dim` and no `defocused` mark (WARN: the measured card sits over the host).

Evidence basis: the card itself is Measured in one clip (B); "default is no card" is Measured across the sample (A); sizes, the 5-6 px blur, the scrim and the entrance are Craft defaults (C).
