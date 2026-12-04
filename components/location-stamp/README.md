---
title: location-stamp
summary: A place or date label over the establishing shot - either small bold caps with an arrow, or a typed lime dot-matrix LED stamp that appears letter by letter.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-GFX-17, R-BRL-06, R-CAP-23, R-CAP-08, R-CAP-38, R-GFX-47
tier: A (R-GFX-17, measured in two clips); stamp colour #B3B913 is an estimate
---

# location-stamp

**Use when:** the line names a place or a date and you show the establishing shot for it (aerial, map, street, satellite): label the place so the viewer locates the story (R-GFX-17, R-BRL-06). Use the LED stamp for a news-style or documentary feel (a war, a crisis, an investigation); use the plain label for a lighter place mention.

**Do not use:** over a talking face (the stamp goes on the establishing shot, R-BRL-06); for the guest's name (that is the name card or ident, R-GFX-08 to R-GFX-13); on every place named; as a lower third.

## What it draws
Two styles (R-GFX-17, A, measured in two clips):

| style | look | measured |
|---|---|---|
| `label` | small bold caps in white with the soft shadow (R-CAP-30), tracked, and a bold arrow from the label to the place it names; **static** | one clip: a place name with an arrow over an aerial shot, on screen 27.8 to 29.4 s (1.6 s) |
| `led` | lime dot-matrix LED stamp with glow, **typed letter by letter** at about 0.07 s per character, mono face; a second line (a date) may be added a moment later | another clip: a city and country stamp about 24.3 to 25.2 s, a date added at 25.67 s, a second place stamp at 84.3 s (reference frame at 25.2 s) |

Colour: the LED stamp uses `stamp_lime` `#B3B913`, the **mean colour estimated from video frames; the core is brighter** (R-GFX-17). The preview lightens the glyph core by about 30% and puts the `#B3B913` glow around it. Do not recolour it (colour must carry meaning, R-CAP-25..28); the label is `speaker_white`.

Dot matrix: the mono face (`mono` token, stand-in JetBrains Mono, weight 800) is masked by a radial-gradient dot grid at 0.11 of the type size, so each capital is about 7 dots tall. No font or image file is used. A themed keyword face is allowed when the content has a visual genre and must be dropped again afterwards (R-CAP-23, A). Only the label and LED styles are measured; the dot size, the 30% core lightening and the sizes (0.062 of frame height for LED, 0.034 for the label) are Craft defaults (C).

## Props
See `props.schema.json`; start from `sample.props.json` (LED) and `sample-label.props.json` (label with arrow).

| prop | default | meaning |
|---|---|---|
| `style` | required | `label` or `led` |
| `lines[]` | required | `{text, t?}`; text is drawn uppercase; a date line gets a later `t` |
| `arrow` | none | label only: `{tx, ty}` target as fractions of the frame |
| `x`, `y` | 0.06, 0.76 (led); 0.10, 0.62 (label) | top-left of the stamp, fractions of the frame |
| `sizeFrac` | 0.062 (led), 0.034 (label) | text size, fraction of frame height |
| `charSec` | 0.07 | seconds per typed character, led only |
| `inT`, `exitT` | 0, none | set `exitT` to the shot cut (measured holds 1.6-2 s) |

## Render
```bash
python3 components/_lib/render.py location-stamp --t 2.6 --out out/stamp.png                                              # LED, finished
python3 components/_lib/render.py location-stamp --props components/location-stamp/sample-label.props.json --t 1.0 --out out/label.png
python3 components/_lib/render.py location-stamp --props my.json --size 1920x1080 --transparent --sequence 0:3 --outdir out/seq   # alpha frames; set plate to none
```
Previews: `preview.png` (LED, 2.6 s), `preview-0.5.png` (LED mid-typing), `preview-label.png` (label with arrow).

## QA hooks (checked by qa/check_design.py)
- LED: `charSec` 0.04-0.12 passes (WARN outside); a line that is still typing when the stamp leaves FAIL; finished stamp held under 0.6 s WARN; more than 2 lines WARN; a line over 24 characters WARN; an `arrow` on an LED stamp WARN.
- Label: one line of at most 20 characters, with an `arrow` (WARN otherwise).
- On screen 1.0-5.0 s passes (measured 1.6-2 s); `exitT` unset WARN; `sizeFrac` outside 0.025-0.09 WARN.
- 9:16 plan: stamp outside the safe zone (top 12%, bottom 22%, sides 6%; craft default) WARN.
- Shot context: stamp over a guest or host shot WARN (R-BRL-06); stamp overlapping a face box FAIL (R-CAP-08).

Evidence basis: both styles Measured in two clips (A); the lime value is an estimate; dot pitch, core lightening, sizes and the safe-zone check are Craft defaults (C).
