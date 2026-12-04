---
title: bumper-2022
summary: The legacy 2022 bumper - blur-in title, subscribe click with SUBSCRIBE turning into SUBSCRIBED and a bell, title dimming to grey, black - and the repeat title card after the host's line. Never for a 2024-26 trailer.
status: tested (rendered with headless Chrome; opening timeline previewed at six times)
rules: R-GFX-01, R-GFX-02, R-GFX-03, R-GFX-04, R-GFX-06, R-TRL-02, R-TRL-60
tier: A for timing and for "legacy only" (measured in both 2022 openings; absent in all six 2024-26 openings); look estimates B
---

# bumper-2022

**Use when:** you are deliberately building a 2022-format trailer (R-TRL-02: bumper 7.3 s, 0.7 s black, then 57-60 s of trailer). **Do not use:** in front of a 2024-26 trailer. The bumper appears in 2 of 8 measured openings, both from 2022, and in none of the six 2024-26 openings, whose first frame is the guest (R-GFX-06, R-TRL-05). `check.py` FAILs if `ctx.era` is `current`.

## What it draws
Placeholders only: a tracked line above, one huge word, a small WITH line, a bold host name. The backdrop here is an original blurred bookshelf with a warm lamp and a dark vignette (R-GFX-02 describes DOAC's as a blurred bookshelf with a warm lamp); use your own plate in a real edit (`backdrop: false`).

| element | design | numbers | basis |
|---|---|---|---|
| title word | One huge white geometric sans word, off-white about #F8F8F0 | About 270 px cap height at 720p; tracked line above, small WITH line and bold caps host name below | Measured (R-GFX-02, tier A); colour is an estimate |
| blur-in | Title blurs in from t = 0 | 0-0.5 s | Measured (R-GFX-01, tier A) |
| subscribe card | White UI card at lower left: red SUBSCRIBE pill, cursor click, pill turns dark grey SUBSCRIBED, bell rings. Run the host's voice-over subscribe ask over the bumper (not drawn) | Click about 0.9-3.5 s (drawn: card in at 0.9, click at 2.2, bell rings 2.4-3.4, card out at 3.5). The click moment inside the window and the bell's swing are craft defaults (C) | Measured window (R-GFX-03, tier A) |
| dim and black | Title dims to grey, then black | Dims about 6.5-7.5 s (drawn 6.5-7.3), black 7.3-8.0 s (total about 7.3 s plus 0.7 s black = 8.0 s) | Measured (R-GFX-01, tier A) |
| repeat (`variant: repeat`) | Title card again after the host's line "So without further ado", with a second subscribe click, then cut to the studio | 6.0 s in all (measured 1:16.6-1:22.6, click 1:16.6-1:19.6, then black 0.24 s: the black is yours); the title is on from the first frame | Measured (R-GFX-04, tier A; R-TRL-60) |

Reference frames (look them up; no frame ships with this repo): Ades at 0.1-8.9 s (file) for the blur-in, click, dim and black; Grov at 0.1-7.3 s (the same face; a USA edition uses "USA" about twice the size of "WITH" and the host name). The host's voice-over ask runs 0.1-8.3 s over the bumper in both clips and later moved to the host message after the black (R-TRL-59; not drawn).

## Props
See `props.schema.json`; start from `sample.props.json` (opening) or `variants/repeat.props.json`. Times are seconds from the bumper's first frame. `sample: true` is metadata only: it lets the library self-test run outside a plan.

## Render
```bash
python3 components/_lib/render.py bumper-2022 --t 1.6 --out out/bumper.png
python3 components/_lib/render.py bumper-2022 --t 2.9 --out out/bumper-click.png
python3 components/_lib/render.py bumper-2022 --props my.json --size 1920x1080 --sequence 0:8 --outdir out/seq     # set "backdrop": false and "plate": "none" for alpha with --transparent
```

## QA hooks (checked by qa/check_design.py)
- FAIL: era `current` (R-GFX-06; downgraded to WARN only when the sample flag is set); opening length outside 6-10 s; click outside the subscribe card's window; repeat card outside 5-7 s.
- WARN: opening not 8.0 s +/- 0.5; blur-in outside 0.3-0.8 s; subscribe card more than 0.35 s from 0.9-3.5 s; dim or black timing off the measured values; black not 0.5-0.9 s; word cap height outside 200-330 px at 720p; missing WITH line or host name; `props.duration` different from the overlay span; a reminder to place the repeat after the host's line.
