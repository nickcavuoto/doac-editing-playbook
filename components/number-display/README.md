---
title: number-display
summary: A glowing money, multiplier or count graphic typed digit by digit as the number is spoken, in the display face and larger than the text around it, with a cyan-to-green escalation in the broad palette.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-CAP-22, 29, 31, 35, 38, R-GFX-20, R-GFX-26, R-BRL-06, R-CAP-08, R-CAP-14
tier: B (R-GFX-26 measured in two clips; the cyan-to-green escalation in one clip, R-CAP-22)
---

# number-display

**Use when:** the guest says an amount of money, a multiplier or a count that carries the line, and you want the figure as a large caption word that arrives as it is spoken (R-GFX-26, R-GFX-20). Numbers carried as large caption words are the default (R-GFX-20, A); this component is that default with a typed, glowing treatment.

**Do not use:** as a numbered-list card (see `numbered-list-card`; the default is no card, R-GFX-19/20), for every number in the answer, over pure B-roll where "the thing counted" is the better proof (R-BRL-06), or in a 2022-format opening (no captions, R-CAP-01).

## What it draws
A block on the empty side of the frame beside the face (or centred on a wide or host shot) with up to three rows per stage:

1. **Lead-in** (optional): small lowercase connective, white with the soft shadow (R-CAP-13, R-CAP-30). Same size as the stack's connectives.
2. **Numerals**: the amount in the display face (`display` token class: fat grotesque, stand-in Archivo Black), **larger than the text around them** (R-CAP-22). Size = connective size x `payloadScale` (default 2.5) x 1.1; measured payload ratios are 2-3x with 1.7x as the low end and about 4x for one shout word (R-CAP-14, A). The characters are **typed one at a time** on the spoken number, for example `4`, `14`, `14.`, `14.5` (R-GFX-26, B, two clips). Default 0.2 s per character (Craft default, C); the untyped rest keeps its width so the block does not jump.
3. **Unit lines** (optional): "MILLION", "DOLLAR OFFER" style lines in the same face and colour at about 0.45x the numerals, landing when the numerals finish typing (Craft default). The measured frame shows Didone-style numerals with a fat-face unit word; this library uses one display family.

Entry is a blur-resolve of 4-12 frames, default 8 (R-CAP-35, A: numbers are one of the listed uses). Exit: cut on the shot cut, or a 2-3 frame defocus (R-CAP-38).

### Colour and escalation
| tone | colour | use | rule | tier |
|---|---|---|---|---|
| `green` | `positive_green` `#7BD654` with glow | dollar or multiplier moment; the 30X-style slab and the 14.5-million figure | R-CAP-22, R-CAP-27, R-CAP-31 | A/B |
| `cyan` | `money_cyan` `#25EAD1` with glow | FIRST stage of an escalation, then switch to green | R-CAP-22 | B, one clip |
| `white` | `speaker_white` `#FBFBFB`, shadow only | restrained palette | R-CAP-24, R-CAP-29 | craft |

The measured escalation: a spelled-out amount in cyan for about 1 s, then the bigger amount in green for about 3.7 s, typed digit by digit (R-CAP-22, R-GFX-26). **Cyan and green are broad-palette colours (R-CAP-29, C)**; in a restrained episode use `white`. The escalation is measured in one clip only, so treat it as a flourish for an energetic topic, not a rule.

## Props
See `props.schema.json`; start from `sample.props.json`. All times are seconds from the start of the component; set each stage `t` to the word timing of the spoken number.

| prop | default | meaning |
|---|---|---|
| `stages[]` | required | `{t, value, prefix?, suffix?, lead?, leadT?, unit?[], unitT?, tone?}`. A stage replaces the previous one at its `t`. |
| `mode` | `broad` | palette mode; `restrained` forbids cyan and green. |
| `side` | `right` | `left`, `right` (empty side beside the face) or `centre` (wide or host shot only). |
| `payloadScale` | 2.5 | numerals vs lead-in, 1.7-4. |
| `charSec` | 0.2 | seconds per typed character, 0.04-0.5 (0.1-0.3 passes the check). |
| `entry`, `blurFrames` | `blur-resolve`, 8 | `pop` or blur-resolve of 4-12 frames. |
| `exit`, `exitT` | `cut`, none | set `exitT` to the shot cut or the end of the amount. |
| `baseFrac`, `widthFrac`, `topFrac`, `leftFrac`/`rightFrac`, `noGlow` | 0.045, 0.42 (0.8 centred), 0.22 (0.30 centred), 0.56, false | layout and glow. |

## Render
```bash
python3 components/_lib/render.py number-display --t 4.2 --out out/number.png                  # preview on a synthetic plate
python3 components/_lib/render.py number-display --props my.json --size 1920x1080 --transparent --sequence 0:5.5 --outdir out/seq   # alpha frames to overlay in your editor (set plate to none)
```
Previews: `preview.png` (4.2 s, second stage complete), `preview-1.0.png` (cyan first stage), `preview-2.5.png` (mid-typing, `$14` of `$14.5`).

## QA hooks (checked by qa/check_design.py)
- `payloadScale` below 1.7 FAIL (numerals must be larger than the text around them); above 4 FAIL.
- Stages must be in strictly increasing time (FAIL). The last stage must finish typing before the overlay ends (FAIL); an earlier stage that is cut off by the next one (WARN). Completed numeral held under 1 s or over 4 s (WARN; the decision table says hold 1-2 s, the measured stage held 3.7 s).
- `charSec` outside 0.1-0.3 (WARN). Blur-resolve outside 4-12 frames (WARN to 20, FAIL beyond).
- Palette: `cyan` in a restrained episode FAIL; `green` in a restrained episode WARN; cyan with no later green stage WARN; more than 3 stages WARN; `noGlow` on a coloured numeral WARN (R-CAP-31).
- Face box clearance on the side the block sits (FAIL, R-CAP-08); centre block on a guest shot (WARN). `side` and `exitT` set (WARN).

Evidence basis: typed numerals Measured in two clips (B); cyan-to-green Measured in one clip (B); palette split is a Synthesizer's reading (C); the 0.2 s typing rate, the unit-line size and the 1-4 s hold limits are Craft defaults (C).
