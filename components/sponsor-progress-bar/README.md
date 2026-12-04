---
title: sponsor-progress-bar
summary: The sponsor-read machinery in one component - the thin white progress bar flush to the bottom edge, the 3-5 s logo sting, the typed-URL call to action with a cursor click, and the black bookends that tie them together.
status: tested (rendered with headless Chrome on a synthetic plate; bar, sting, CTA and full read previewed)
rules: R-GFX-07, R-EPI-12, R-EPI-13, R-EPI-14
tier: B (measured in one episode's three reads; the host-message bar in one 2024-03 clip)
---

# sponsor-progress-bar

**Use when:** a long-form episode carries a host-read sponsor break (R-EPI-12: the measured episode has three reads in two breaks, 167.1 s in total, 2.2% of runtime, placed at 54.7% and 74.7% of runtime, no "Sponsored" label, no chapter marker). **Do not use:** inside a trailer, in a guest answer, or in a Clips short. Do not label a read "Sponsored" or add an ad chapter on the strength of one episode (R-EPI-12; other episodes label "Ads" chapters, check your era and platform). The measured pattern is one episode; it is a reconstruction, not DOAC's stated method.

## What it draws
| variant | rule | what it draws | numbers | tier |
|---|---|---|---|---|
| `progress-bar` | R-EPI-13 | Full-width white bar flush to the bottom edge, growing linearly from 0 to 100% over the read and resetting at the next read | Height 10 of 360 px = 2.8% of frame height (about 30 px at 1080p); colour #FFFFFF to #FEFCF4 (drawn #FEFEFA) | B |
| `progress-bar` with `mode: host-message` | R-GFX-07 | Thin white bar along the bottom edge of the host's message, fixed speed rather than fitted to the length | About 20 px per second across 1280 px: 33 px at 92.6 s, 222 at 100, 364 at 110, 718 at 125, 1014 at 140, 1169 at 149.8; full at about 153-155 s. Absent in four other host messages; era 2024-03 | B (one clip) |
| `logo-sting` | R-EPI-13 | The sponsor's wordmark in a corner, mid-read. The placeholder is a ring-and-tick mark with `YOUR BRAND`; replace it with the sponsor's licensed logo. Fade in and out over 0.25 s is a craft default | 3-5 s. Measured corners: upper-left (white wordmark), top-right (colour mark and wordmark), top-left (white mark and wordmark) | B |
| `cta` | R-EPI-13 | UI-style URL field (white pill with a globe icon), the URL typed letter by letter, a "Let's go!" button, an animated cursor that glides to the button and clicks (button presses, ripple). Button colour is the green token (craft default) | Runs over the last 6-15 s of the read; typing about 7 s in the one measured read (the source does not say whether that is the typing or the whole CTA, so `typeDur` is exposed: default 6.4 s) | B |
| `full-read` | R-EPI-13, R-EPI-14 | All of the above on one timeline: black bookend with a 1 s fade-up at the start, bar across the read, sting at about one third in, CTA over the last `ctaDur` s, black at the end | Black bookends 0.56-1.16 s (default 0.86 s each); fade-up 1 s | B |

Reference frames (look them up; no frame ships with this repo): the bar at the read start, a logo sting over a host profile close-up, and a CTA with the URL typed and the bar near full are in the measured full episode (McC episode file at 4156 s, 4199 s, 5690 s and 5714.5 s); the host-message bar is Gree at 92.6, 100, 125 and 149 s.

## Around the component (the rest of the build, from R-EPI-13 and R-EPI-14)
- Cover the read with the host on three reused angles (front sharp, front tighter and softer, dark profile close-up); keep the cut rate modest (6 cuts in 60.7 s, 10 in 58 s, 2 in 48.4 s); no pause of 1 s or more inside a read (R-EPI-14).
- One read had a 12.7 s full-screen product screen recording; the other two had no product footage (R-EPI-13).
- Master the read about 3 LU hotter than the interview (reads at -13.4 LUFS against the interview's -16.2 to -16.8; one read at -16.3, LRA 2.0-2.7) (R-EPI-14, R-DEL-02). Return with a hard cut from black to the host in the normal set; the guest follows within 14 s or the next chapter's question comes straight away.
- The host's read may sit in a different, dimmer set (one measured read: mean luma 60 against the standard host look); plan a separate pick-up for sponsor reads (R-ING-09, craft default C).

## Props
See `props.schema.json`; start from `sample.props.json` (full read, 60 s) or `variants/*.props.json` (bar, host-message bar, sting, CTA). Times are seconds from the overlay's first frame. `sample: true` is metadata only.

## Render
```bash
python3 components/_lib/render.py sponsor-progress-bar --t 57.2 --out out/read-end.png      # full read near the end: bar at 97%, URL typed, click
python3 components/_lib/render.py sponsor-progress-bar --t 22 --out out/sting.png            # logo sting at one third in
python3 components/_lib/render.py sponsor-progress-bar --props my.json --size 1920x1080 --transparent --sequence 49:60 --outdir out/seq   # alpha frames (set "plate":"none")
```

## QA hooks (checked by qa/check_design.py)
- FAIL: sting outside 3-5 s; CTA outside 6-15 s; sting overlapping the CTA; URL still typing when the CTA ends; click before the URL is complete.
- WARN: bar height outside 1.8-4% of frame height; read outside 30-90 s (measured 48.4-60.7 s); sting not about one third into the read (20-60%); bookends outside 0.56-1.16 s or missing; typing outside 4-9 s; host-message speed outside 15-25 px/s, and a reminder that it is one clip; the word "sponsor" in visible text (no label was measured); `props.duration` more than 1 s from the overlay span.
- Sample props carry no FAIL.
