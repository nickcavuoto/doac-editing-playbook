---
title: carousel-cta-slide
summary: The last slide of a 4:5 carousel - a generic ask in the caption word stack (one payload word, a green positive word), a white outline handle pill, an optional serif note and a completed swipe row. Adaptation (craft default), not measured on DOAC.
status: tested (rendered with headless Chrome at 1080x1350; sample and one variant previewed; placeholder text only)
rules: R-CAP-14, R-CAP-20, R-CAP-24, R-CAP-25, R-CAP-26, R-CAP-27, R-CAP-30
tier: C - Adaptation (craft default), not measured on DOAC. The caption rules above are measured in the openings; a call to action, the handle pill, the margins and the swipe row are craft defaults, not DOAC facts
---

# carousel-cta-slide

**Adaptation (craft default), not measured on DOAC.** No DOAC carousel and no DOAC call to action was measured: this slide only reuses the caption roles (`word-stack-caption`) for a generic ask. The wording is yours; the placeholders are `YOUR HANDLE` and `YOUR LOGO`.

**Use when:** the carousel ends and you ask for one thing (follow, save or share). **Do not use:** for slide 1 (use `carousel-hook-slide`), or to ask for more than one thing (one idea per slide).

## What it draws
| element | spec | rule | tier |
|---|---|---|---|
| ask | the caption word stack: connectives small, ONE payload word 2-3x the connectives, one green positive word, at most ONE red word, a serif word for the thought; 2-4 lines, about 12 words or fewer | R-CAP-14, 20, 26, 27, 30 | A for the roles; C for the ask |
| handle pill | white outline, white caps, no fill, no colour (colour must carry meaning, R-CAP-25) | - | C |
| note | an optional serif italic line under the pill, 8 words or fewer | R-CAP-20 | C |
| logo tile | an optional white tile with heavy black caps, top left | R-PKG-05 | C on a slide |
| swipe row | all dots, the last slide the long pill; no SWIPE arrow on the last slide | - | C |
| safe area | 0.08 of the width each side, 0.07 top, 0.12 bottom | - | C |

## Props
See `props.schema.json`; start from `sample.props.json`. `words` is a flat list of `{ text, role, br? }`; `handle` is the account to follow (never a link: an image cannot be tapped); `note` and `brand` are optional. Variant in `variants/`: `save-share.props.json` (a save-and-follow ask in restrained mode with a note and a logo tile, studio ground, slide 7 of 7). Placeholder text only: replace `YOUR HANDLE` and the words.

## Render
```bash
python3 tools/render_previews.py carousel-cta-slide                                              # regenerate this folder's previews
python3 components/_lib/render.py carousel-cta-slide --size 1080x1350 --out out/cta.png           # sample
python3 components/_lib/render.py carousel-cta-slide --props my.json --size 1080x1350 --out out/cta-mine.png
```

## QA hooks (checked by qa/check_design.py)
- FAIL: no words; more than 4 lines or a line of more than 6 words; more than 40 words; `payloadScale` outside 1.7-4; 3 or more red words; an empty handle or one over 40 characters; a side margin under 0.06; a swipe index outside 1..total or a total outside 2-20; a bottom band smaller than the swipe row.
- WARN: a line of 5-6 words; more than 12 words; `payloadScale` above 3; 2 red words; green or cyan roles in `restrained` mode; the `host` role; a handle over 24 characters or a link in the handle; a note over 8 words; no payload word; a swipe index other than the total; a side margin under 0.08; no swipe count or a total outside 3-10; a plan frame that is not 4:5.
- The sample props carry no FAIL and no WARN at a 4:5 frame; at a 16:9 plan frame (the self-test) they get only the 4:5 notice.

## Not encoded
The wording of an ask, its placement in the carousel (the last slide is a craft default) and any follow or save result (none was measured).
