---
title: word-stack-caption
summary: The default DOAC caption - a 1-4 line stack beside the face, built word by word on the spoken word, with the payload word 2-3x the connectives.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-CAP-01, 04, 05, 07, 08, 13, 14, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 30, 31, 33, 34, 35, 36, 38
tier: A (measured in 6 of 6 captioned openings)
---

# word-stack-caption

**Use when:** a guest speaks to camera in a 2024-or-later style opening (R-CAP-01, R-CAP-04). **Do not use:** in a 2022-format opening (none), over pure B-roll, silent host reactions, fades or the hold before black (R-CAP-05).

## What it draws
A stack of 1-4 lines (5 max), 2-4 words per line, placed on the empty side of the frame beside the face, never over eyes, mouth or face (R-CAP-07/08). Words appear whole in ONE frame at the moment they are spoken (R-CAP-33); the first word of a new shot lands on that shot's first frame (R-CAP-34). Emphasis comes from role, not decoration:

| role | look | rule |
|---|---|---|
| connective | small, lowercase, white, soft shadow | R-CAP-13, 24, 30 |
| payload | 2-3x size, black weight, uppercase | R-CAP-14 |
| reflective | high-contrast serif, italic | R-CAP-20 |
| friction | red stencil/condensed; one red word per stack, max two (R-CAP-26) | R-CAP-21, 25 |
| positive | green, glow | R-CAP-27, 31 |
| number / money | display face, larger, glow | R-CAP-22 |
| host | amber, italic, flat (see host-question-caption) | R-CAP-28 |

## Props
See `props.schema.json`; start from `sample.props.json`. Times are seconds from the start of the component; align them to the transcript's word timings.

## Render
```bash
python3 components/_lib/render.py word-stack-caption --t 1.5 --out out/word-stack.png                  # preview on a synthetic plate
python3 components/_lib/render.py word-stack-caption --props my.json --size 1920x1080 --transparent --sequence 0:3 --outdir out/seq   # alpha frames to overlay in your NLE
```

## QA hooks (checked by qa/check_design.py)
- payloadScale between 1.7 and 4; at most 5 lines; at most 4 words per line (warn above 4); no more than 2 friction words per stack; entry frames 4-12 for blur-resolve; `side` set; exit set to the shot cut.
