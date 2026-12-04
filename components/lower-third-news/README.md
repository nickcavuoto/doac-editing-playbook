---
title: lower-third-news
summary: The one allowed lower third - a small amber semi-bold line centred at the bottom, on from 0 to at least 1.3 s, for a news-style interview only.
status: tested (rendered with headless Chrome on a synthetic plate)
rules: R-GFX-08, R-TRL-19, R-TRL-25, R-CAP-28, R-CAP-30, R-CAP-31
tier: A for "no lower third in a guest trailer" (R-GFX-08, R-TRL-25); B for the amber news exception (measured in one clip)
---

# lower-third-news

**Use when:** the trailer is a chronological, news-style interview that names the guest at once (R-TRL-19: lower third from 0.0 s). In the one measured case it sat over a split-screen opening. **Do not use:** in any guest-led 2024-26 trailer. A conventional name lower third appears in 1 of 8 measured openings; the other seven carry the name on a card or by voice-over (R-GFX-08, R-TRL-25). Use `name-ident-card` instead. `check.py` FAILs if `ctx.format` is not `news`.

## What it draws
One line of small type, centred horizontally at the bottom of the frame, hard cut in on the first frame and hard cut out at `duration`:

| property | value | basis |
|---|---|---|
| colour | amber `host_amber` (#FFC600), flat, no glow | Measured (R-GFX-08); no glow on amber (R-CAP-31) |
| weight | semi-bold (600) | Measured (R-GFX-08) |
| position | centred at the bottom | Measured (R-GFX-08) |
| time | 0.0 s to at least 1.3 s | Measured, one clip (R-GFX-08) |
| content | title plus surname on one line ("Title Guest Name") | Measured, one clip |
| shadow | soft, about 3-4 px at 720p, down-right, no outline | R-CAP-30 (tier A, caption rule) |
| size | 4% of frame height (about 29 px at 720p), bottom edge 9.5% above the frame bottom | Craft default (C): the measured size was not recorded |

The amber is the same colour DOAC gives the host's voice in captions (R-CAP-28); here it labels the guest, so keep the news format's logic consistent and do not mix it with amber host captions in the same shot.

Reference frame (look it up; no frame ships with this repo): Zele at 0.6 s, a split screen with a white divider and an amber lower third.

## Props
`text` (required), optional `sub` (the measured lower third had one line), `duration` (seconds, 1.3 or more), `sizeFrac`, `bottomFrac`. See `props.schema.json` and `sample.props.json`. `sample: true` appears only in the sample, so the library self-test can run outside a plan; delete it from a real overlay plan.

## Render
```bash
python3 components/_lib/render.py lower-third-news --t 0.8 --out out/lower-third.png
python3 components/_lib/render.py lower-third-news --props my.json --size 1920x1080 --transparent --sequence 0:2 --outdir out/seq   # alpha frames (set "plate":"none")
```

## QA hooks (checked by qa/check_design.py)
- FAIL: `ctx.format` is not `news` (R-GFX-08; downgraded to WARN only when the sample flag is set); on screen under 1.3 s; empty text.
- WARN: overlay starts after 0.1 s (the measured one starts at 0.0 s); more than 38 characters; colour other than amber; type above 5.5% of frame height or inside the 8% bottom safe zone; `props.duration` different from the overlay span.
