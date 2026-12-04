---
title: thumbnail-address
summary: A 1280x720 thumbnail in the "address" voice - guest left mid-speech, host right reacting, a Title Case second-person claim in the centre column, ONE solid square-cornered red rectangle behind the emotional word, one white logo box top-left.
status: tested (rendered with headless Chrome; sample and two variants previewed; placeholder faces and placeholder text only)
rules: R-PKG-01, R-PKG-02, R-PKG-03, R-PKG-04, R-PKG-05, R-PKG-06, R-PKG-07, R-PKG-08, R-PKG-09, R-PKG-10, R-PKG-14
tier: A for the layout, claim size, single red box and voice (measured on 8 of 8 thumbnails); B for the single-face exception and the testing advice; face art, font family and the logo placeholder are craft defaults (C)
---

# thumbnail-address

**Use when:** the episode teaches a skill or issues a warning and the hook is best said TO the viewer (R-PKG-08, "address" family; measured: Greene, Pearlman, Zelenskyy). **Do not use:** when the guest's own line is the hook (use `thumbnail-quote`), or to repeat the title's wording or the trailer's first line (R-PKG-09: 0 of 8 verbatim).

## What it draws
One 1280x720 still (all px below are 720p; the template scales by frame height, so 1920x1080 works). It is a finished image, not an overlay: it draws its own opaque background. The faces are original flat-vector placeholders; replace them with your own tight crops.

| element | spec | rule | tier |
|---|---|---|---|
| canvas | 1280x720, near-black `#050505` (samples #000000, #020001, #010101, #120805) or `studio` = a dark blue-grey blurred studio | R-PKG-02 | A |
| faces | guest on the LEFT mid-speech (mouth open in 6 of 7); host on the RIGHT reacting, mouth closed, looking at the lens; each cropped tight: forehead to chin 55-75% of frame height (default 0.55), eyes at 25-45% down (default 0.34), cropped by the frame edge | R-PKG-03, R-PKG-04 | A |
| skin | lift the faces so skin is the second-brightest thing after the text; no glow, stroke or gradient on text | R-PKG-02 | A |
| logo | white rectangle, heavy black caps, about 164 x 60 px at x 36, y 30 (measured 150-170 x 58-62 at x 33-200, y 28-90). The only brand element: no guest name, episode number, date or show title. Placeholder text `YOUR LOGO` only | R-PKG-05 | A |
| claim | white heavy neo-grotesque (Inter Black here; the DOAC family is not identifiable at JPEG size, C), centred in the middle column (measured about 52% of the width; this engine allows up to 0.62 because Inter Black is wide), NO outline or shadow, 2-4 lines (2-5 seen), cap height 100-150 px (14-21% of height; default 0.14 = 100.8 px), 4-8 words (mean 6.1), the largest object in the frame | R-PKG-06 | A |
| emphasis | exactly ONE device: one word or one line on a solid, square-cornered red rectangle with white letters, on the last or second-to-last line; the word is the emotional keyword; mask swear words with an asterisk. Reds measured: #FE0000, #F60405, #F83435, #FF3034, #FD343A (single-pixel samples) | R-PKG-07 | A |
| voice | address family: Title Case, second person (measured: "How To Know If Someone Hates You", "They Are Lying To You") | R-PKG-08 | B |
| exception | `faces: "single"` draws one face and shifts the claim right: the one measured single-face exception (a 2022 file) | R-PKG-10 | B |

Width note: with Inter Black, a line of about 10 characters at 0.14 cap height fills a 0.56 column. The engine shrinks ALL lines together until the widest fits; `check.py` estimates that shrink and warns when the cap height falls below 100 px, so write short lines (the sample's longest is 9 characters).

Reference thumbnails (look them up on the public video pages; none ships here): greene-yrwSOMFZvHY (address family, red box on one word), pearlman-4qfxHfBJ3Mw, zelenskyy-5x9dkYIRb58 (2026, address family, red box on one word).

## Write the claim
1. Write it as its own hook for the click, not the title and not the trailer's first line. Source it from a description bullet, a later trailer beat, a chapter, a title clause, or the title's idea in the guest's voice (R-PKG-09, A).
2. 4-8 words, Title Case, second person ("you", "your"), split over 2-4 short lines.
3. Pick the one emotional keyword and put it on the last or second-to-last line; that word gets the red box.
4. Test one variable at a time: face placement, expression, text and where it goes, a new element, small icons, the logo (R-PKG-14, B, insider; single-variable rule in R-QA-07).

## Props
See `props.schema.json`; start from `sample.props.json`. `lines` is an array of `{ text, boxWord? , boxLine? }`. Variants in `variants/`: `single-face.props.json` (the R-PKG-10 exception, four lines), `box-line.props.json` (the whole line on the red rectangle, studio background). Optional `title` and `trailerFirstLine` let `check.py` fail a claim that repeats them. Placeholder text only: replace `YOUR LOGO` and the claim.

## Render
```bash
python3 components/_lib/render.py thumbnail-address --out out/thumb.png                         # sample, 1280x720
python3 components/_lib/render.py thumbnail-address --props my.json --size 1920x1080 --out out/thumb-1080.png
python3 tools/render_previews.py thumbnail-address                                              # regenerate this folder's previews
```
Then swap the placeholder faces for your own crops in an image editor (keep the layout numbers above) or draw them as image layers under the type.

## QA hooks (checked by qa/check_design.py)
- FAIL: no lines, more than 5 lines, fewer than 2 or more than 12 words; `capFrac` outside 0.12-0.23 or an estimated shrunken cap height under 85 px; no red box, more than one boxed line, the box on a line earlier than second-to-last, a `boxWord` not in its line, both `boxWord` and `boxLine`; glow, stroke, outline, shadow or gradient keys; the claim repeating the `title` or `trailerFirstLine`.
- WARN: 1 or 5 lines; words outside 4-8; `capFrac` outside 0.139-0.21; estimated cap under 100 px; `widthFrac` outside 0.45-0.62; `boxRed` outside the measured reds; unmasked swear word; logo missing, outside 150-170 x 58-62, or carrying a name, number, date or show title; `faces: "single"`; `faceFrac` outside 0.55-0.75; `eyeFrac` outside 0.25-0.45; lowercase words (not Title Case); no second-person word.
- Sample props carry no FAIL and no WARN.

## Not encoded
The black-and-red text bars with a centre illustration (R-PKG-10, one file: bespoke). Any CTR or A/B result: none was measured (R-PKG-14 is an insider statement).
