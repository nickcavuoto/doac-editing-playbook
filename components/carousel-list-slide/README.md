---
title: carousel-list-slide
summary: A short list on a 4:5 slide that gives two or three items on paper cards and withholds the last one as a true mosaic, under a caption-style title (a number word, ONE red word) and an optional serif teaser. Adaptation (craft default), not measured on DOAC.
status: tested (rendered with headless Chrome at 1080x1350; sample and one variant previewed; placeholder text only)
rules: R-GFX-22, R-TRL-28, R-CAP-14, R-CAP-20, R-CAP-22, R-CAP-26, R-CAP-30
tier: C - Adaptation (craft default), not measured on DOAC. The mosaic block rule and the give-two-or-three rule are measured in the trailers and the card graphics (tier A and B); their translation to a still slide, the card size, the margins and the swipe row are craft defaults
---

# carousel-list-slide

**Adaptation (craft default), not measured on DOAC.** The measured source is the numbered card with a mosaic-redacted item (`mosaic-redaction`, `numbered-list-card`: give two or three, hide the rest); this component stacks the same cards on a 1080x1350 still. No DOAC carousel was measured.

**Use when:** a body slide lists a few items and the strongest one is the reason to swipe or to read on. **Do not use:** when every item is the payload (put one idea per slide with `carousel-quote-slide`), or for a long list: a slide holds 5 cards at most, 2-3 readable plus the hidden one.

## What it draws
| element | spec | rule | tier |
|---|---|---|---|
| title | the caption word stack: a number word in the display face that promises the count, ONE payload word 2-3x the connectives, at most ONE red word, a serif word for the thought | R-CAP-14, 20, 22, 26 | A |
| cards | paper cards (`#F2EFE6`, ink text, serif numeral at the left) in the safe width, 0.105 of the slide height each | - | C |
| readable items | two or three; about 6 words or fewer each | R-GFX-22, R-TRL-28 | A |
| hidden item | at least one, the LAST and strongest: a true mosaic of the card's own pixels (average down to blocks, scale back up with no smoothing), block size at least 0.25 of the type size (default 0.34); no letter is readable; never a blur | R-GFX-22, R-TRL-28 | A |
| teaser | an optional serif line that points at the withheld item | R-CAP-20 | C |
| swipe row | one dot per slide; the current slide a long pill; SWIPE with an arrow | - | C |

The title shrinks to the space the cards leave; the payload:connective ratio never changes. The mosaic is clipped to the card rectangle, so the side margins hold. The title's number counts every card, hidden ones included ("3 habits" = two readable cards and one hidden).

## Props
See `props.schema.json`; start from `sample.props.json`. `title` is a flat word list of `{ text, role, br? }`; `items` is an array of `{ text, hidden? }`. Variant in `variants/`: `two-items.props.json` (two readable cards and one hidden, restrained mode, studio ground, slide 4 of 7). Placeholder text only: replace the title and the items.

## Render
```bash
python3 tools/render_previews.py carousel-list-slide                                             # regenerate this folder's previews
python3 components/_lib/render.py carousel-list-slide --size 1080x1350 --out out/list.png         # sample
python3 components/_lib/render.py carousel-list-slide --props my.json --size 1080x1350 --out out/list-mine.png
```

## QA hooks (checked by qa/check_design.py)
- FAIL: no readable item or more than 4; no hidden item; `blockFrac` under 0.25; more than 6 cards; an item of more than 10 words; more than 4 title lines, a title line of more than 6 words or more than 40 title words; `payloadScale` outside 1.7-4; 3 or more red title words; a side margin under 0.06; a swipe index outside 1..total or a total outside 2-20; a bottom band smaller than the swipe row.
- WARN: 1 or 4 readable items; the hidden item not last; `blockFrac` under 0.3; 6 cards; an item of 7-10 words; a hidden item that repeats a readable one; a title number that differs from the card count; a digit not in the `number` role; 2 red words; green or cyan roles in `restrained` mode; the `host` role in the title; card sizes that squeeze the title; a side margin under 0.08; no swipe count, a total outside 3-10, an index of 1 or the last; a plan frame that is not 4:5.
- The sample props carry no FAIL and no WARN at a 4:5 frame; at a 16:9 plan frame (the self-test) they get only the 4:5 notice.

## Not encoded
The trailer timing of the mosaic (the 1.0 s hold of R-TRL-28: a still has no time), the click or reveal sound, and any engagement result (none was measured). The card size and spacing are craft defaults.
