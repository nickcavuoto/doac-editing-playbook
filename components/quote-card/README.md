---
title: quote-card
summary: The other party's words as large white curly-quoted type at frame centre, beside a clip, with the guest defocused behind it.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-GFX-24, R-CAP-42, R-CAP-30, R-CAP-35, R-CAP-37, R-BRL-11, R-CAP-08, R-CAP-14
tier: B (R-GFX-24 measured in one clip); R-CAP-42 curly quotes A
---

# quote-card

**Use when:** you need to bring a third party's or the other side's words into the guest's story (a message, a statement, a clip's key line) and the viewer should read them while the clip plays beside them (R-GFX-24).

**Do not use:** for the guest's own words (that is a caption: `word-stack-caption`), for a long statement (it is a phrase card), or where there is no clip or picture for the quote to sit beside and you want a one-claim text card (R-CAP-11 full-frame text card is the other device).

## What it draws
- **Quote**: the other party's words in **large white type** (token `speaker_white` `#FBFBFB`, soft shadow R-CAP-30) at frame centre, in the free area beside the clip. Style `serif` (default) is an italic high-contrast serif (R-CAP-42, A); style `sans` is large heavy sans caps (R-CAP-42: a capitalised sans quote is measured at 108 s in one clip).
- **Curly quotation marks** around the phrase (R-CAP-42, A). The card adds the outer pair and converts straight quotes inside the text to curly ones. The opening mark hangs in the margin on the serif style.
- **Optional source line**: small tracked caps under the quote (craft default, C).
- **Clip beside it**: composite your clip, call interface or waveform in the free area on the `clipSide` (default right). The measured frame at 58.5 s shows a call UI, a waveform, the quote, and the other party's clip at right, with the guest blurred at left (R-GFX-24, B, one clip; 57.54 to 60.46 s = 2.9 s). `showSlot` draws a dashed placeholder for previews only.
- **Guest defocused**: blur the guest shot under the card so the quote and the clip are the sharp things (R-GFX-24, R-BRL-11). Gaussian about 10 px at 720p (craft default, C). In previews, `defocus` blurs the synthetic plate.
- **Entry**: blur-resolve 9 frames by default (documentary-format habit, R-CAP-37, B); `pop` is allowed. The entry for this card was not separately measured, so treat it as a Craft default (C).

## Props
See `props.schema.json`; start from `sample.props.json`.

| prop | default | meaning |
|---|---|---|
| `quote` | required | the other party's words |
| `source` | none | small caps attribution |
| `style` | `serif` | `serif` italic or `sans` heavy caps |
| `clipSide` | `right` | where your clip sits: `right`, `left`, `none` |
| `sizeFrac` | 0.085 serif, 0.062 sans | type size as a fraction of frame height; shrinks to fit |
| `entry`, `blurFrames` | `blur-resolve`, 9 | |
| `inT`, `exitT` | 0, none | set `exitT` to the end of the clip |
| `defocus`, `showSlot` | 10, false | preview aids only |

## Render
```bash
python3 components/_lib/render.py quote-card --t 1.5 --out out/quote.png                          # preview on a synthetic plate
python3 components/_lib/render.py quote-card --props my.json --size 1920x1080 --transparent --sequence 0:2.9 --outdir out/seq   # alpha frames; set plate to none and showSlot to false
```
Previews: `preview.png` (1.5 s) and `preview-0.1.png` (2-3 frames in, mid blur-resolve).

## QA hooks (checked by qa/check_design.py)
- Empty quote FAIL; over 14 words WARN, over 30 words FAIL (craft default); type size under 0.045 or over 0.14 of frame height WARN.
- Straight quotes in the source or a quote already wrapped in quotation marks (WARN, R-CAP-42).
- On screen 1.5-4.5 s passes (measured 2.9 s); `exitT` unset (WARN); `showSlot` left on (WARN); `clipSide` none (WARN: quote-only variant); blur-resolve outside 4-12 frames (WARN).
- Shot context: quote over a face that is not marked `defocused` (FAIL, R-CAP-08 and R-GFX-24); over a black or card shot (WARN).

Evidence basis: the card is Measured in one clip (B); curly quotes Measured (A). Type sizes, the source line, the 9-frame entrance and the 10 px defocus are Craft defaults (C).
