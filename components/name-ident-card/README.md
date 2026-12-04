---
title: name-ident-card
summary: Six name idents in one component (single card, flash-three, cinemascope, stage outline, portrait, credential sequence), each with its measured timing, plus the rule that a 2024-26 guest trailer lands the card on a flash or whip and a sound hit.
status: tested (rendered with headless Chrome on a synthetic plate; every variant previewed)
rules: R-GFX-09, R-GFX-10, R-GFX-11, R-GFX-12, R-GFX-13, R-GFX-15, R-GFX-16, R-GFX-33, R-GFX-37, R-TRL-20, R-TRL-21, R-TRL-22, R-TRL-24, R-TRL-25
tier: A for duration, flash and hit rules (R-GFX-09, R-GFX-16, R-GFX-33); B for every variant's look (each measured in one clip)
---

# name-ident-card

**Use when:** a guest trailer needs the guest's name on screen once, as a card (R-TRL-20, R-TRL-25: a 2024-26 trailer carries no conventional lower third). Pick the variant that fits the guest and the moment (table below). **Do not use:** as a lower third (see `lower-third-news` for the news-interview exception), for a second name card in the same trailer (every trailer measured carries one ident), or after the long story it introduces: put the ident before the long story or lesson (R-TRL-24, tier A).

## What it draws
One card per overlay. The component draws only the type and the effects that sit on top of the footage (flashes, whip blur, bars); the footage under the card (host shot, archive clips, black-and-white wide, stage clips) is yours. A hard cut out at `duration` is built in: nothing is drawn after it.

| variant | rule | look | timing (seconds from the card's first frame) | tier |
|---|---|---|---|---|
| `single-card` | R-GFX-09 | Heavy grotesque caps, white, centred low, a short rule and a small tracked descriptor under it, soft shadow, optional dark scrim. Styling is a craft default; the rule fixes only the length. | 1.4-3.7 s. Measured single cards: 1.36, 2.0, 2.6 (+1.1 wide = 3.7), 2.7. Silent title card 2.7-3.7 s (R-TRL-20) | A (length); look C |
| `flash-three` | R-GFX-10, R-GFX-33 | Three white flash cuts on the host's spoken name. Yellow heavy grotesque caps, cap height about 11% of frame height, hard extruded dark shadow, centred over the lower middle; then a rose-pink surname on a black-and-white wide. Yellow equals the host's voice colour (R-CAP-28), so it uses `host_amber`; rose uses `accent_rose`. | Name first visible at 0.2; flashes at 0.64, 1.32 and 1.92; surname from 1.92; card ends at 2.72 (measured 23.48-26.2 in the source clip). Flash luma 211 and 222 at the first two cuts | B |
| `cinemascope` | R-GFX-11, R-GFX-29 | 2.76:1 window (1280x464 at 720p, black bars 128 px each at 720p), giant white caps first name then surname, hard cut between the words. In the source clip the subject is cut out and walks in front of the letters: export the letters as their own layer and put your subject matte above them. For an actor or performer only (R-GFX-30). | About 2.64 s (35.76-38.4); card lands 0.3 s before the host's voice. Cut between words mid-card (`splitT`, default 1.2) | B |
| `stage-outline` | R-GFX-12, R-GFX-33 | Thin outlined first name over a heavy surname set to the same width, white flash on entry, hard cut out after 1.36 s, then a flash montage of seven clips of 0.04-0.48 s each (the montage is your footage; the component only checks its lengths). | 1.36 s hold. The card landed 1.7 s after the spoken name on a bass hit | B |
| `portrait` | R-GFX-13, R-GFX-37 | Whip out of the guest (about 12 frames of speed blur), studio portrait on black with soft-blurred copies either side and a faded kaleidoscope disc behind the head, wide bold glowing white name (cap height about 50 px at 720p), a small cyan-green sub-line rotated slightly and partly behind the head, whip into the next footage. The portrait here is an original placeholder silhouette: replace it with the guest's studio portrait. | 2.0 s total (40.9-42.9): whip in 0-0.5, hold, whip out in the last 0.25 | B |
| `credential-sequence` | R-GFX-15 | Framed photos on a dark textured HUD panel with a small pull quote, a pale cyan "No 1" mark, red HUD corners and X marks, parallax slides between cards (background texture, photo, mark and text move at different speeds), ending on a name card and an RGB-split glitch out. Quote text is about 1.5% of frame height; numeral and name are about 8x larger. | 5.5-12 s. Measured 5.5 s (three credential cards plus a name card, about 1.4 s each, glitch 0.2 s). A 12 s version exists as voice-over claims with one proof shot each (R-TRL-20): build that in your editor, not here | B (2022-format clip only) |

Reference frames (look them up; no frame ships with this repo): `flash-three` McCo at 24.30 s and 25.60 s; `cinemascope` Hart at 36.5 s; `stage-outline` Toml at 21.3 s; `portrait` Pear at 41.4-43.8 s; `credential-sequence` Grov at 15.2-20.2 s.

## The landing rule (R-GFX-16, tier A; R-GFX-33, R-TRL-22)
A 2024-26 guest trailer lands the name card on a flash or whip AND a sound hit. Measured: McCo three white flashes plus a level step at 23.5 s; Toml white-out and a +21 dB bass onset at 21.16 s; Pear whip into the card. The audio side is inferred from RMS, not heard (tier A on the picture, audio inferred). Set `flash` to `white` (0.04-0.16 s at full, 0.6 s decay for a name flash; R-GFX-33) or `whip` (0.4-1.0 s, R-GFX-37), and set `hit: true` once you have placed the audio hit after a drop in level. `check.py` WARNs if no flash is set or no hit is flagged. Say the name within 2 s of the card (R-TRL-21): set `spokenAt`.

## Props
See `props.schema.json`; start from `sample.props.json` (single card) or one of `variants/*.props.json` (one file per variant, each previewed). Times are seconds from the card's first frame. Placeholder text only: replace `FIRST NAME`, `SURNAME`, `YOUR NAME` and the descriptor.

## Render
```bash
python3 components/_lib/render.py name-ident-card --t 1.5 --out out/ident.png                                    # sample (single card) on a synthetic plate
python3 components/_lib/render.py name-ident-card --props components/name-ident-card/variants/flash-three.props.json --t 2.5 --out out/flash-three.png
python3 components/_lib/render.py name-ident-card --props my.json --size 1920x1080 --transparent --sequence 0:2.72 --outdir out/seq   # alpha frames; set "plate":"none"
```

## QA hooks (checked by qa/check_design.py)
- FAIL: single-card, flash-three, cinemascope, portrait shorter than 1.4 s or longer than 3.7 s; stage-outline outside 1.3-3.7 s; credential-sequence outside 5.5-12 s (R-GFX-09). Whip length outside 0.4-1.0 s (R-GFX-37). Name spoken more than 2 s from the card (R-TRL-21). `flash-three` without exactly three increasing flash times inside the card. Stage-outline montage clip outside 0.04-0.48 s.
- WARN: era `current` and no flash or whip set, or no sound hit flagged (R-GFX-16); `props.duration` not equal to the overlay span; `spokenAt` missing; cinemascope used when the guest is not a performer (R-GFX-30) or a ratio other than 2.76:1 (never 2.39:1); credential sequence in a 2024-26 plan (measured in a 2022 clip); card type over the face box of a shot (craft default).
- Sample props carry no FAIL.

## Not encoded
The title-by-genre sequence for an author (R-GFX-14: logotype parody, red condensed serif, skewed wide caps, Victorian inline display on black-and-white eye crops, cuts every 0.9-1.0 s) is bespoke per guest and is not built here. Audio under the card is inferred from level, never heard (R-TRL-22).
