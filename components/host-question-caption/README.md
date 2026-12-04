---
title: host-question-caption
summary: The interviewer's own words as a caption in the host amber, on the same stack layout as the guest, with a blur-in and opacity-fade variant for the documentary format.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-CAP-06, 07, 08, 14, 28, 31, 35, 36, 37, 38, 46, R-CUT-17
tier: A for the colour and layout (R-CAP-28, measured in 4 of 6 captioned openings); B for the opening-question and documentary motion (R-CAP-46, R-CAP-37, one clip each)
---

# host-question-caption

**Use when:** the interviewer speaks on screen or over the guest listening, and you caption the interviewer's words (R-CAP-28). Show the host, or the guest listening, while the question plays (R-CUT-17). Use the `documentary` format for a restrained, serious, interpreted-interview opening, and for a plain opening question such as a greeting (R-CAP-46).

**Do not use:** for guest words (use `word-stack-caption`), for the host's voice as narration over B-roll unless you accept the caption sitting on picture (R-CUT-18, R-CAP-05), in a 2022-format opening (no captions at all, R-CAP-01), or as a subtitle layer (R-CAP-45 is a different device: two centred lines, about 18 px at 720p).

## What it draws
The same word-stack layout as the guest caption (1-4 lines, 5 at most, 2-4 words per line, on the empty side beside the face, R-CAP-07/08), but every word is **amber `#FFC600`** (token `host_amber`, range `#E6B600` to `#F7CC12`; measured values: `#FFC600`, `#E6B600`, `#F7CC12`, about `#E0A940` in a news-style clip), italic, **flat: no glow** (R-CAP-31: red and yellow stay flat). Shadow is the standard soft drop shadow (R-CAP-30). Amber is the only colour code held constant inside a clip (R-CAP-28), so never rotate colours for variety.

One word of the question may be flagged `emphasis`: it becomes the heavy payload (black weight, uppercase, default 2x the host words) and stays amber, as when the host stresses one pronoun or verb in a question (R-CAP-14). Emphasis is optional; many host captions are plain.

| format | entry | exit | rule | tier |
|---|---|---|---|---|
| `standard` | whole word in one frame (`pop`), or 4-12 frame blur-resolve | cut on the shot cut, or 2-3 frame defocus | R-CAP-33, 35, 38 | A |
| `documentary` | blur-resolve, 8-10 frames (0.35-0.4 s), default 9 | opacity fade 0.4-0.5 s, no blur (default 0.45 s) | R-CAP-37 | B, one clip |

Opening question (R-CAP-46, B, one clip): a plain caption in the host colour, blur-in, beside the host's face, held about 1.1 s (measured 1.3 to 2.4 s in the one clip). Hold it only while the host speaks.

Trailing words may stay soft when the question trails off: set `heldBlur` on the word (R-CAP-36).

Picture rule (R-CUT-17, A): when the host asks, show the host (question in the host colour) or the guest listening. Do not hide the question under B-roll. Caption follows the audio, not the picture (R-CAP-06): on a guest-listening cutaway the host's words still carry the host colour.

## Props
See `props.schema.json`; start from `sample.props.json`. Times are seconds from the start of the component, aligned to the transcript word timings.

| prop | default | meaning |
|---|---|---|
| `words[]` | required | `{t, text, br?, emphasis?, heldBlur?}`. `br` ends the line. |
| `format` | `standard` | `documentary` switches to blur-in and fade-out. |
| `side` | `right` | the empty side of the frame, opposite the host's face. |
| `entry` | `pop` | standard format only: `pop` or `blur-resolve`. |
| `blurFrames` | 8 (9 documentary) | frames. Documentary 8-10; standard 4-12. |
| `exit`, `exitT`, `fadeSec` | `cut` (`fade` documentary), none, 0.45 | `exitT` = shot cut or end of the question. |
| `payloadScale` | 2.0 | emphasis word versus host words, 1.7-4. |
| `baseFrac`, `widthFrac`, `topFrac`, `leftFrac`/`rightFrac` | 0.045, 0.38, 0.22, 0.56 | layout, fractions of the frame. |

Colour is not a prop: every word is the host amber on purpose.

## Render
```bash
python3 components/_lib/render.py host-question-caption --t 1.6 --out out/host-question.png          # preview on a synthetic plate
python3 components/_lib/render.py host-question-caption --props my.json --size 1920x1080 --transparent --sequence 0:3 --outdir out/seq   # alpha frames to overlay in your editor (set plate to none)
```
Previews: `preview.png` (t 1.6 s, question complete), `preview-0.14.png` (3 frames into the first blur-in).

## QA hooks (checked by qa/check_design.py)
- Layout as the guest stack: at most 5 lines (FAIL), 1-4 normal, at most 4 words per line (WARN), caption column must not overlap the face box of the shot it sits on (FAIL, R-CAP-08).
- `payloadScale` 1.7-4 (FAIL otherwise). More than 14 words, or more than 2 emphasis words (WARN, craft default).
- `documentary`: blur-in 8-10 frames, exit `fade`, fade 0.4-0.5 s (each WARN). `standard` with `blur-resolve`: 4-20 frames (FAIL outside), above 12 is a quiet-opener value (WARN); an opacity fade in the standard format (WARN).
- `side` and `exitT` set (WARN). On screen longer than 6 s (WARN, R-CAP-46). Over a B-roll or archive shot (WARN, R-CUT-17).
- Colour is checked by the plan checker: the episode may carry only one red (R-CAP-25) and every colour must be a token.

Evidence basis: colour and layout are Measured (A). Documentary blur-in and fade are Measured in one clip (B). The `emphasis` word styling and the 14-word and 6 s limits are Craft defaults (C).
