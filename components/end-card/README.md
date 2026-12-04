---
title: end-card
summary: The closing card of an episode (9.3 s, static, topographic texture, empty slots) and of a Clips upload (9.5 s, low-key portrait, stacked show title, tilted sticker, caps labels, slow push-in), with the end-screen slots left empty.
status: tested (rendered with headless Chrome; both variants previewed)
rules: R-EPI-15, R-EPI-16, R-CLP-07, R-CLP-08, R-CLP-09, R-DEL-01, R-DEL-07, R-EPI-19
tier: A for duration (9.3-9.6 s across three files); B for both designs (each measured in one or two files)
---

# end-card

**Use when:** the last guest line of an episode or a Clips upload has finished and you hard-cut to the end card (R-CLP-07: hard cut from the guest's phrase, no host sign-off; R-EPI-15: the episode closes on a shot of the guest, a bed, a fade to black, then a hard cut to the card). **Do not use:** for a vertical short, which gets its own end treatment (a 4.35 s "Watch Now" overlay or a persistent logo bug, R-DEL-07), or on a trailer.

## What it draws
Both variants hard-cut in and out. The card is baked into the delivered file (R-DEL-01). The empty slots are for the platform's end-screen widgets (a video, a channel avatar, a subscribe button): leave them empty. The slot placement is a craft default (C).

| variant | rule | design | numbers | tier |
|---|---|---|---|---|
| `clips` | R-CLP-08 | Low-key centred portrait of the host (an original placeholder silhouette here: use your own portrait), the stack `YOUR / SHOW / WITH HOST NAME` (small tracked line, huge geometric word, small tracked line), a white tilted sticker at the lower right of the word, caps labels where end-screen widgets sit: one at the left ("WATCH LAST EPISODE" in 2022, "WATCH THE FULL EPISODE" in 2023) and one at the right ("SUBSCRIBE"). | 9.5 s (9.48 and 9.56 s measured). Slow push-in about 8% over 6 s, then it holds; the labels stay put so they remain over the widgets | A (length), B (design) |
| `episode` | R-EPI-16 | Static: black ground with a faint topographic texture, the word "subscribe" with a hand-drawn arrow, a white block logo, an empty circle for the channel avatar, two empty 16:9 rectangles over the words "you'll love these!", and "shot on <camera>" in small type. | About 9.3 s; logo about 200 x 70 px at 640 wide (31% x 9.7% of the frame); no push-in | A (length), B (design) |

Reference frames (look them up; no frame ships with this repo): `episode` the McC full-episode file at 7566-7574 s; `clips` the Clips-pair file at 312 s (the ADE clip, end card with portrait, stack, sticker and labels).

Craft choices that are not measured (C): the portrait's tint and position, which side each label goes, the placement of the two 16:9 slots, the circle's size and the sticker's wording. The brief's own layout reading of the Clips card is "two caps labels, one left, one right"; `leftLabels` and `rightLabels` accept up to two entries each if your end screen has more widgets, and `check.py` warns when the total is not two.

## Sound (not drawn; R-CLP-07, R-CLP-09, R-EPI-19, R-EPI-15)
- Clips card: the last 0.3 s of the interview is digital silence before the cut; make the card's sound about 4-5 dB louder than the interview (end card -14.0 LUFS on one clip; that it is music is inferred, tier B). Listen to confirm.
- Episode card: closing shot and end card measured at -20.7 LUFS in the one episode (R-EPI-19). Two different measured behaviours: do not average them.
- Episode closing, from R-EPI-15: the last guest shot cuts to a 24.3 s shot of the guest writing in a notebook fading in from dark, a continuous bed starting at the cut after about 2 s of near-silence (-70 to -80 dB), fade to black over 1.5 s, hard cut to the card.

## Props
See `props.schema.json`; start from `sample.props.json` (Clips card) or `variants/episode.props.json`. Placeholders only: `YOUR`, `SHOW`, `WITH HOST NAME`, `YOUR LOGO`, `shot on YOUR CAMERA`. The card draws its own ground, so `plate` is unused.

## Render
```bash
python3 components/_lib/render.py end-card --t 6.5 --out out/end-card.png
python3 components/_lib/render.py end-card --props components/end-card/variants/episode.props.json --t 4 --out out/end-card-episode.png
python3 components/_lib/render.py end-card --props my.json --size 1920x1080 --sequence 0:9.5 --outdir out/seq     # set "showSlots": false for the export
```

## QA hooks (checked by qa/check_design.py)
- FAIL: duration under 8.8 s or over 10.2 s (R-EPI-16, R-CLP-07).
- WARN: duration outside 9.3-9.6 s; Clips push-in outside 5-12% or outside 4-8 s; label count other than one left and one right, labels not in caps, no sticker; push-in on the episode card; `showSlots` still true (guides drawn); 9:16 frame (use the vertical short's own end treatment); `props.duration` different from the overlay span.
- Sample props carry no FAIL.
