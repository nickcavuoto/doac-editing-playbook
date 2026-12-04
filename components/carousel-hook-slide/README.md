---
title: carousel-hook-slide
summary: Slide 1 of a 4:5 carousel - a near-black ground, a centred white heavy claim of 2-4 lines and 4-8 words, ONE solid square-cornered red rectangle on the last or second-to-last line, a white logo tile and a swipe row. Adaptation (craft default), not measured on DOAC.
status: tested (rendered with headless Chrome at 1080x1350; sample and one variant previewed; placeholder text only)
rules: R-PKG-02, R-PKG-05, R-PKG-06, R-PKG-07, R-PKG-08, R-PKG-09
tier: C - Adaptation (craft default), not measured on DOAC. The thumbnail rules above are measured on 8 of 8 thumbnails (tier A); their translation to a 1080x1350 still, the cap-height range, the margins and the swipe row are craft defaults
---

# carousel-hook-slide

**Adaptation (craft default), not measured on DOAC.** The measured source is the 1280x720 thumbnail (see `thumbnail-address` and `thumbnail-quote`); this component carries its claim rules to a still 4:5 slide. No DOAC carousel was measured.

**Use when:** the first slide of a carousel must stop the scroll with one claim (a skill, a warning or the speaker's own line). **Do not use:** for slides 2 onward (use `carousel-quote-slide`, `carousel-list-slide` or `carousel-cta-slide`); for a claim that repeats the post's title or the second slide's first line (R-PKG-09: 0 of 8 measured thumbnails repeat the title); when you need faces (the thumbnail face rules R-PKG-03/04 are not translated: this slide has no faces, so lay it over your own image with `ground: "none"` if you want one).

## What it draws
One 1080x1350 still. All sizes are fractions of the slide height, so the component also renders at 1080x1080 or 1080x1920, but the margins below are written for 4:5.

| element | spec | rule | tier |
|---|---|---|---|
| ground | near-black `#050505` (thumbnail samples #000000, #020001, #010101, #120805), or `studio` = a dark blue-grey soft-lit room, or `none` = transparent | R-PKG-02 | A for black; C for the rest |
| claim | white heavy neo-grotesque (Inter Black here), centred, NO outline, shadow, glow or gradient, 2-4 lines, 4-8 words, the largest object on the slide; default cap height 0.085 of the slide height (115 px of 1350); the engine shrinks all lines together until the widest fits the side margins | R-PKG-06 | A for lines, words, no effects; C for the slide cap height |
| emphasis | exactly ONE device: a solid, square-cornered red rectangle (`#FE0000`, sampled reds #F60405 to #FF3034) with white letters, on one word or one line, on the last or second-to-last line; mask swear words with an asterisk | R-PKG-07 | A |
| voice | `address` = Title Case, second person; `quote` = lowercase or sentence case, the speaker's own words | R-PKG-08 | B |
| logo tile | white rectangle, heavy black caps, top left, placeholder text `YOUR LOGO`; the only brand element | R-PKG-05 | A for the idea; C for the size on a slide |
| safe area | 0.08 of the width each side, 0.07 top, 0.12 bottom (the bottom band holds the swipe row and platform UI) | - | C |
| swipe row | one dot per slide, the current slide a long white pill, and SWIPE with an arrow on every slide but the last | - | C |

Write the claim as its own hook, not the title and not the second slide's first line. Pick one emotional keyword and put the red box on it, on the last or second-to-last line.

## Props
See `props.schema.json`; start from `sample.props.json`. `lines` is an array of `{ text, boxWord?, boxLine? }`. `voice` is read by `check.py` only. The red `#FE0000` is a sampled thumbnail red, not a design token: it is passed as `boxRed`. Variant in `variants/`: `quote-voice.props.json` (lowercase speaker voice, whole line boxed, studio ground, slide 1 of 7). Placeholder text only: replace `YOUR LOGO` and the claim.

## Render
```bash
python3 tools/render_previews.py carousel-hook-slide                                            # regenerate this folder's previews
python3 components/_lib/render.py carousel-hook-slide --size 1080x1350 --out out/hook.png        # sample
python3 components/_lib/render.py carousel-hook-slide --props my.json --size 1080x1350 --out out/hook-mine.png
```

## QA hooks (checked by qa/check_design.py)
- FAIL: no lines; more than 5 lines; fewer than 2 or more than 12 words; `capFrac` outside 0.045-0.16 or an estimated shrunken cap height under 0.045 of the slide height; no red box, or more than one boxed line; a `boxWord` not in its line, or both `boxWord` and `boxLine`; glow, stroke, outline, shadow or gradient keys; a claim that repeats `title` or `nextSlideText`; a side margin under 0.06; a swipe index outside 1..total or a total outside 2-20; a bottom band smaller than the swipe row.
- WARN: 1 or 5 lines; words outside 4-8; `capFrac` outside 0.06-0.12 or an estimated cap height under 0.06; the box earlier than the second-to-last line; a box on more than two words; `boxRed` outside the sampled reds; an unmasked swear word; the wrong voice (lowercase words in `address`, no second-person word in `address`, Title Case in `quote`); a logo tile carrying a number, episode or long text; a side margin under 0.08; no swipe count, a total outside 3-10, an index other than 1; a plan frame that is not 4:5.
- The sample props carry no FAIL. Run against a 16:9 plan frame (as `qa/check_design.py --self-test` does) they get only the 4:5 notice.

## Not encoded
Face placement and crop (R-PKG-03/04), the black-and-red text bar exception (R-PKG-10) and any click-through result (none was measured). The cap-height range and margins are craft defaults for a 4:5 column, not DOAC numbers.
