---
title: dictionary-card
summary: A short definition card for a named concept - serif word, IPA, "noun phrase", two-line definition - on the right over a defocused speaker for about 1.7 s.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-CAP-44, R-BRL-11, R-CAP-35, R-CAP-38, R-CAP-30
tier: B (measured in one clip; no equivalent in the other seven sampled openings)
---

# dictionary-card

**Use when:** the guest names a concept that the audience may not hold in their head and the line is better for a one-glance definition (R-CAP-44). Only when the term is spoken on screen at that moment; the card anchors to the spoken word (R-GFX-47).

**Do not use:** more than once or twice in an opening (single-clip evidence: it is a flourish, not a system), for a term the viewer already knows, or as a text slide: a long definition belongs in the guest's own words.

## What it draws
One block on the right side of the frame (R-CAP-44), left-aligned:

| row | look | size (fraction of frame height) |
|---|---|---|
| defined word | high-contrast serif, white, soft shadow | 3.1 x the definition size, about 0.11 |
| IPA | grotesque regular, 78% white, with slashes | about 0.95 x the definition size |
| part of speech | serif italic, `noun phrase` by default | about 1.15 x the definition size |
| rule | thin hairline, 55% white | 4 x the definition size wide |
| definition | grotesque regular, one or two lines | 0.036 (about 26 px at 720p) |

Measured (R-CAP-44, B, one clip): serif word, IPA, "noun phrase", two-line definition, right side, over the defocused speaker, **about 1.7 s** (39.92 to 41.6 s in that clip; reference frame at 40.5 s). Everything else in the table (sizes, hairline, 78% IPA, 6-frame blur-resolve entrance) is a **Craft default (C)**.

The speaker behind the card is defocused so the card is the sharp thing (R-BRL-11, A: McCo dictionary card over defocused speaker). The component draws the card only. **In your editor, blur the shot under the card** (Gaussian blur about 10 px at 720p, about 15 px at 1080p, on the clip itself) for the same 1.7 s. For previews, `defocus` blurs the synthetic plate by the same amount.

## Props
See `props.schema.json`; start from `sample.props.json`.

| prop | default | meaning |
|---|---|---|
| `word` | required | the term |
| `definition[]` | required | one or two lines, about 40 characters each |
| `ipa` | none | pronunciation with slashes |
| `pos` | `noun phrase` | label under the IPA |
| `inT`, `exitT` | 0, none | set `exitT` = `inT` + about 1.7 |
| `side` | `right` | measured on the right |
| `blurFrames` | 6 | blur-resolve entrance, craft default |
| `defocus` | 10 | preview only: plate blur at 720p |
| `baseFrac`, `widthFrac`, `leftFrac`, `topFrac` | 0.036, 0.36, 0.58, 0.30 | layout |

## Render
```bash
python3 components/_lib/render.py dictionary-card --t 1.0 --out out/dictionary.png                 # preview on a synthetic plate
python3 components/_lib/render.py dictionary-card --props my.json --size 1920x1080 --transparent --sequence 0:1.7 --outdir out/seq   # alpha frames; set plate to none
```
Previews: `preview.png` (1.0 s) and `preview-0.08.png` (2 frames in, mid blur-resolve).

## QA hooks (checked by qa/check_design.py)
- On screen 1.2-2.4 s passes; outside that WARN; under 0.8 s or over 4 s FAIL.
- At most 2 definition lines (FAIL above); 1 line or no IPA (WARN); a line over 44 characters (WARN); a term over 3 words (WARN).
- `side` other than right (WARN: one clip); `exitT` unset (WARN); blur-resolve over 12 frames (WARN).
- Shot context: card over a face that is not marked `defocused` (WARN, R-BRL-11); over B-roll, archive or black (WARN).

Evidence basis: duration and content are Measured in one clip (B). Defocus under proof is Measured in several clips (R-BRL-11, A). All sizes and the entrance are Craft defaults (C).
