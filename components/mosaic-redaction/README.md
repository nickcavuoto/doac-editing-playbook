---
title: mosaic-redaction
summary: A short list shown as cards in which two or three items are readable and the rest are pixelated so no letter can be read - the list cliffhanger.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-GFX-22, R-TRL-28, R-GFX-47, R-CAP-38
tier: B (R-GFX-22 is an outside analyst's reading of a real DOAC frame, one episode); R-TRL-28 (hide at least one item) is A
---

# mosaic-redaction

**Use when:** the trailer teases a list ("the things that ...") and must withhold the best item so the viewer needs the episode (R-TRL-28, A): give two or three items, hide the rest, and keep the withheld item the strongest. The device is a list of cards in which the readable ones can be read and the hidden one is pixelated (R-GFX-22).

**Do not use:** to hide an item and then say it aloud or caption it elsewhere (never give the answer to a hidden item, R-GFX-22, R-TRL-28), when every item is shown (that is just a list), or as a decoration with no spoken word anchoring it (R-GFX-47).

## What it draws
- A row (or column) of paper cards, one per item, each landing on its spoken word (`items[].t`). Readable cards carry the item in serif (or heavy sans) ink on off-white paper, with a soft table shadow.
- A card with `hidden: true` is drawn at full size and then **mosaicked**: the card image is averaged into blocks whose side is `blockFrac` x the card's type size (default 0.34) and scaled back up with no smoothing, so the card edges and the type become coarse squares. A mosaic, not a blur: a blur can be reversed by eye; the blocks hold no letter shapes. `blockFrac` 0.25 is the floor (about 2.8 blocks across a capital letter); the check FAILs below it.
- The measured device (R-GFX-22, B, an outside analyst's frame in one review video at 6:30): a mosaic over the card **and the fingers holding it**, while two other cards (one-word items such as air and sunlight) stay legible on the table. The card design here (paper, shadow, type) is a Craft default (C), not measured.

### Doing it on real footage (your editor)
The component draws a graphic list. To redact real footage, apply the same idea to the shot: add a mosaic or pixelate effect on a mask that tracks the card and the hands, block size about a third of the card's type height, so no letter is readable. Keep the other cards sharp. Do not reveal the item later in a caption (R-TRL-28).

## Props
See `props.schema.json`; start from `sample.props.json`.

| prop | default | meaning |
|---|---|---|
| `items[]` | required, 2+ | `{text, t?, hidden?}`; reveal the hidden card last |
| `layout` | `row` | `row` or `column` |
| `style` | `serif` | type on readable cards: `serif` or `sans` |
| `blockFrac` | 0.34 | mosaic block / type size; 0.25-1.2 |
| `paper`, `topFrac` | `#F2EFE6`, 0.5 | card colour; vertical centre |
| `exitT` | none | cut time |

## Render
```bash
python3 components/_lib/render.py mosaic-redaction --t 3.0 --out out/mosaic.png                     # preview on a synthetic plate
python3 components/_lib/render.py mosaic-redaction --props my.json --size 1920x1080 --transparent --sequence 0:4 --outdir out/seq   # alpha frames; set plate to none
```
Previews: `preview.png` (3.0 s, all three cards) and `preview-1.2.png` (the two readable cards, before the hidden one lands).

## QA hooks (checked by qa/check_design.py)
- No hidden item FAIL (R-TRL-28); no readable item FAIL; readable items other than two or three WARN (R-GFX-22); more than 6 cards WARN.
- `blockFrac` under 0.25 FAIL (letters would be readable); under 0.30 WARN.
- A hidden card that appears before a readable one WARN (withhold last); a hidden text that repeats a readable text WARN; items out of time order WARN; last card held under 0.8 s WARN; `exitT` unset WARN; list over a black shot WARN (R-GFX-47).

Evidence basis: pixelating the card and hands is one outside analyst's reading of one frame (B); hiding at least one item is Measured across several trailers (A, R-TRL-28). Card look, mosaic ratio and hold limits are Craft defaults (C).
