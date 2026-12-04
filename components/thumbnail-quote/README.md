---
title: thumbnail-quote
summary: A 1280x720 thumbnail in the "quote" voice - the guest's own words in lowercase or sentence case in the centre column, ONE solid square-cornered red rectangle behind one word, guest left and host right, one white logo box top-left.
status: tested (rendered with headless Chrome; sample and two variants previewed; placeholder faces and placeholder text only)
rules: R-PKG-01, R-PKG-02, R-PKG-03, R-PKG-04, R-PKG-05, R-PKG-06, R-PKG-07, R-PKG-08, R-PKG-09, R-PKG-10, R-PKG-14
tier: A for the layout, claim size, single red box and voice (measured on 8 of 8 thumbnails); B for the single-face exception and the testing advice; face art, font family and the logo placeholder are craft defaults (C)
---

# thumbnail-quote

**Use when:** the guest's own line is the hook (R-PKG-08, "quote" family; measured: Hart, Tomlinson, Adesanya, Grover, McConaughey, plus four 2026 thumbnails on a channel-page tile with a lowercase claim and one red-boxed word). **Do not use:** for a skill or warning addressed to the viewer (use `thumbnail-address`), or with a line that is also the title or the trailer's first line (R-PKG-09).

## What it draws
The same 1280x720 still as `thumbnail-address` (same engine, `components/_lib/thumbnail-helpers.js`); only the voice of the words differs. Everything below is a still at 720p; the template scales by frame height. The faces are original flat-vector placeholders.

| element | spec | rule | tier |
|---|---|---|---|
| canvas | 1280x720, near-black `#050505` or `studio` (dark blue-grey blurred studio; the sample uses it) | R-PKG-02 | A |
| faces | guest LEFT mid-speech (mouth open in 6 of 7), host RIGHT reacting with mouth closed; tight crops, forehead to chin 55-75% of height (default 0.55), eyes 25-45% down (default 0.34), cropped by the edge | R-PKG-03, R-PKG-04 | A |
| logo | white rectangle, heavy black caps, about 164 x 60 px at x 36, y 30; the only brand element. Placeholder `YOUR LOGO` | R-PKG-05 | A |
| claim | white heavy neo-grotesque, centred, no outline or shadow, 2-4 lines, cap height 100-150 px (default 0.14 = 100.8 px), 4-8 words (mean 6.1), the largest object | R-PKG-06 | A |
| emphasis | exactly ONE solid square-cornered red rectangle with white letters on one word or one line, on the last or second-to-last line (measured boxed words: sh*t, depressed, legend!, cold, alcohol, damaged, waste, stress). Reds #FE0000, #F60405, #F83435, #FF3034, #FD343A. Mask swear words with an asterisk (the `masked-word` variant shows it) | R-PKG-07 | A |
| voice | quote family: lowercase or sentence case, the guest's own words; NO quotation marks were measured | R-PKG-08 | B |

The same width note applies: Inter Black is wide, so keep lines to about 10 characters; `check.py` estimates the shrink and warns under 100 px cap height.

Reference thumbnails (look them up on the public video pages; none ships here): hart-5sCGZAcXKWg (four-line quote, red box on one word, logo top-left, black ground), tomlinson-lylGyddTiGg, adesanya-br5jH40svQ4 (the single-face exception), grover-PjSFlFqxyGc, mcconaughey-QMzxNfX-uAg (the black and red bars exception).

## Write the claim
1. Use a line the guest actually said, or the title's idea in the guest's voice (R-PKG-09, A: sources are a description bullet, a later trailer beat, a chapter, a title clause, the title's idea in the guest's voice). It must not be the title and not the trailer's first line.
2. 4-8 words, lowercase or sentence case, split over 2-4 short lines.
3. Box the emotional keyword on the last or second-to-last line.
4. If a line contains "you" or "your", confirm the guest said it and set `spokenByGuest: true`; otherwise it belongs in the address family.

## Props
See `props.schema.json`; start from `sample.props.json`. Same shape as `thumbnail-address` (`lines`, `boxWord` / `boxLine`, `boxRed`, `faces`, `faceFrac`, `eyeFrac`, `capFrac`, `widthFrac`, logo props, `title`, `trailerFirstLine`) plus `spokenByGuest`. Variants in `variants/`: `sentence-case.props.json` (sentence case, `I` capitalised) and `masked-word.props.json` (swear word masked with an asterisk inside the box). Placeholder text only.

## Render
```bash
python3 components/_lib/render.py thumbnail-quote --out out/thumb-quote.png
python3 components/_lib/render.py thumbnail-quote --props my.json --size 1920x1080 --out out/thumb-quote-1080.png
python3 tools/render_previews.py thumbnail-quote
```

## QA hooks (checked by qa/check_design.py)
- FAIL: the same structural checks as `thumbnail-address` (lines, words, cap size, exactly one box on the last or second-to-last line, no glow/stroke/shadow/gradient, claim repeating `title` or `trailerFirstLine`).
- WARN: the same size, colour, logo and face warnings; plus Title Case reading (that is the address family); a second-person word without `spokenByGuest`; `quoteMarks` set (no quotation marks were measured).
- Sample props carry no FAIL and no WARN.

## Not encoded
Black/red text bars with a centre illustration and the 2022 single-face file are one-off layouts (R-PKG-10); the single-face option is drawn, the bars are not.
