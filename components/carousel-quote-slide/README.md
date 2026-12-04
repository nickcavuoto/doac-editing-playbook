---
title: carousel-quote-slide
summary: One quoted idea on a 4:5 slide in the caption word stack - connectives small, ONE payload word 2-3x, ONE red word, green for the solution, serif for the reflective word, curly quotation marks, an optional amber question line and a credit. Adaptation (craft default), not measured on DOAC.
status: tested (rendered with headless Chrome at 1080x1350; sample and one variant previewed; placeholder text only)
rules: R-CAP-07, R-CAP-14, R-CAP-20, R-CAP-22, R-CAP-24, R-CAP-25, R-CAP-26, R-CAP-27, R-CAP-28, R-CAP-29, R-CAP-30, R-CAP-31, R-CAP-42
tier: C - Adaptation (craft default), not measured on DOAC. The caption rules above are measured in the openings (tier A for scale and colour roles, B for the palette modes); their translation to a still slide, the margins, the line cap and the swipe row are craft defaults
---

# carousel-quote-slide

**Adaptation (craft default), not measured on DOAC.** The measured source is the moving caption stack of `word-stack-caption` (and the amber question of `host-question-caption`); this component freezes the same roles on a 1080x1350 still. No DOAC carousel was measured.

**Use when:** a body slide carries one quoted idea (one sentence of a speaker, one rule, one turn of thought). **Do not use:** for the first slide (use `carousel-hook-slide`), for a list (use `carousel-list-slide`), or for more than about 24 words: split the idea over two slides (one idea per slide).

## What it draws
A centred (or left) stack of 2-5 lines, 2-4 words per line, between the safe margins. Emphasis comes from the word role, not decoration:

| role | look | rule | tier |
|---|---|---|---|
| connective | small, lowercase, white, soft shadow | R-CAP-13, 24, 30 | A |
| payload | 2-3x the connectives (default 2.5), black weight, uppercase | R-CAP-14 | A |
| reflective | high-contrast serif italic, for the thought word | R-CAP-20 | A |
| friction | the ONE red word of the stack (a second is the limit) | R-CAP-25, 26 | A |
| positive | green with glow, for the solution (broad mode) | R-CAP-27, 31 | B |
| number / money | display face, larger, glow (broad mode) | R-CAP-22 | A |
| host | the interviewer's question: amber italic, flat, in `question`, not in the answer | R-CAP-28 | A |

Curly quotation marks wrap the answer (R-CAP-42), set in the serif at the size of the word beside them. `mode: "restrained"` uses white, red and amber only; `"broad"` adds green and cyan (R-CAP-29). The stack shrinks every size by one factor until it fits the safe area, so the payload:connective ratio never changes. Colour carries meaning only: the credit line and the swipe row are white.

The slide has a 0.08 side margin, 0.07 top and 0.12 bottom (the bottom band holds the swipe row). These and the swipe row are craft defaults (C).

## Props
See `props.schema.json`; start from `sample.props.json`. `words` is a flat list of `{ text, role, br? }` (`br` ends a line); `question` is an array of 1-2 short lines; `source` is a credit line. Variant in `variants/`: `number.props.json` (a number word in the display face, studio ground, broad mode, slide 3 of 5). Placeholder text only: replace the words and `SPEAKER NAME`.

## Render
```bash
python3 tools/render_previews.py carousel-quote-slide                                            # regenerate this folder's previews
python3 components/_lib/render.py carousel-quote-slide --size 1080x1350 --out out/quote.png       # sample
python3 components/_lib/render.py carousel-quote-slide --props my.json --size 1080x1350 --out out/quote-mine.png
```

## QA hooks (checked by qa/check_design.py)
- FAIL: no words; more than 6 lines or a line of more than 6 words; more than 40 words; `payloadScale` outside 1.7-4; 3 or more red words; outline or stroke keys; a side margin under 0.06; a swipe index outside 1..total or a total outside 2-20; a bottom band smaller than the swipe row.
- WARN: 6 lines; a line of 5-6 words; more than 24 words; `payloadScale` above 3 (a shout); 2 red words; green or cyan roles in `restrained` mode; the amber `host` role inside the answer; more than 2 question lines or a question line over 4 words; straight quotation marks; a digit not set in the `number` or `money` role; both `quote` and `reflective` serif roles; no payload word; a credit over 5 words; a side margin under 0.08; no swipe count, a total outside 3-10, an index of 1 or the last (those are the hook and the call to action); a plan frame that is not 4:5.
- The sample props carry no FAIL. Run against a 16:9 plan frame (as `qa/check_design.py --self-test` does) they get only the 4:5 notice.

## Not encoded
The word-by-word build on the spoken word and the blur-resolve entry (R-CAP-33..36: a still has no time), the face clearance (R-CAP-08: there is no face), and the neon accent colours (R-CAP-31 allows glow on neon words only: the accents are left to the plan).
