---
name: doac-shorts-9x16
description: "Cut a 9:16 vertical short or a vertical version of a trailer in the DOAC style. Use when the user says: make a short, vertical cut, reel, TikTok, Shorts, 9:16, reframe for vertical, ratios pass, vertical captions, safe zones, short from the trailer, excerpt from the interview. Uses the measured interview-excerpt short (R-CLP-12 to R-CLP-17) first, then clearly separate adaptation advice for 1080x1920."
title: "Skill: doac-shorts-9x16 (vertical short: measured System 1, then adaptation)"
summary: "Cut a roughly 90 s vertical interview excerpt as the measured System 1 short was cut, then apply labelled craft-default adaptation for safe zones, caption sizes, reframing a 16:9 source and turning a locked trailer into a vertical cut. Never blends the two measured shorts."
status: "working draft, unofficial independent study"
evidence tier mix: "Part 1 is B: two measured shorts from one week (System 1 clearly DOAC footage; System 2 not identified as DOAC footage and not to be averaged with it). Part 2 is Adaptation (craft default), not measured on DOAC, tier C. No vertical trailer was measured."
---

# doac-shorts-9x16

Only two vertical shorts were measured, from one week; everything under "Adaptation" is a craft default, not measured on DOAC. Distils chapter [13 Clips and shorts](../../docs/13-clips-and-shorts.md) Parts B-D and [shorts-9x16](../../playbooks/shorts-9x16.md); recipe [Story Recipe 8](../../playbooks/recipes.md). Agent role: shorts-adapter (`variants/short-*.json`, stage 14). Horizontal clips: [doac-clips-16x9](../doac-clips-16x9/SKILL.md). Playbook: [trailer-9x16](../../playbooks/trailer-9x16.md).

## Pick one system (never blend) [B] (R-CLP-18)

| | System 1: interview excerpt (use this) | System 2: tips short (caption style and bug only) |
|---|---|---|
| source | 92.1 s, 24 fps, 608x1080 copy (native master unrecoverable) | 67.2 s, 30 fps; speaker and set not identified as DOAC |
| shots | about 46, 29.3 cuts per minute (lower bound) | 3 shots, 1.8 cuts per minute |
| captions | five treatments, speaker-coded | yellow #F2FC21 caps with a 3 px black outline, 1-3 words |
| brand | none at frame 1; 4.35 s "Watch Now" overlay at the end | persistent show bug top-left |
| rules | R-CLP-12 to R-CLP-17 | R-CLP-18 |

There is no measured vertical trailer, and the "ratios" pass is never defined; write no DOAC value for it (R-ROL-02, R-DEL-08 [C]).

## Inputs

A finished episode or the source of a locked trailer, `words.json`, a story sheet for the excerpt, the UHD master if possible, `brief.json` (aspect ratios).

## Part 1. Measured steps (System 1) [B]

1. **Start mid-claim with the claim on screen** as a title box on frame 1: black rounded rectangle, white caps, last word in rose (about #E06C7C, visual estimate). No bumper, logo or host intro (R-CLP-12).
2. **Reframe every shot as a full-height 9:16 window that follows the face:** eyes about 28% from the top on mediums, a tighter punch-in for emphasis and reactions, look-room on profiles. No split screen, stacked two-up, letterbox or blurred-background fill (R-CLP-17).
3. **Code the speaker by caption colour:** guest white, host amber-yellow (about #F2C14B, estimate), guest accent words rose with one cyan and one cream. Captions below the mouth (y 57-74% of frame height), never over the face (R-CLP-14). The same colour logic runs in the trailers (R-CAP-24, R-CAP-28 [A]).
4. **Mix five caption treatments:** title box; one big word per beat; cumulative phrase build; serif-italic emphasis word at about 1.5x; small two-line subtitle over B-roll. 1-4 words at a time changing every 0.15-0.5 s, cap height 40-90 px on a frame 1080 px high (the measured file is 608x1080) (R-CLP-15).
5. **Cut fast:** mean shot 2.0 s, longest 5.7 s; host reaction close-ups as rhythm (12 of 46 shots, one file); treated stills or cut-outs picture the noun within 0.5 s (R-CLP-16).
6. **End on the host's unanswered question** over the guest listening, then a 4.35 s overlay burned over live picture: "Watch Now", the show logo, the show title and platform icons. An overlay, not an end card (R-CLP-13, R-DEL-07).
7. **Asterisk swear words** in every caption (R-CAP-41 [A]) and upload privately first to see whether the platform flags the audio (R-DEL-06).
8. **Audio:** measured -17.5 LUFS (LRA 2.3) and -15.0 (LRA 6.3) on the two shorts ([`reference/sound-and-music.md`](../../reference/sound-and-music.md); R-SND-41 is the Clips rule). No other sound facts exist.

## Part 2. Adaptation (craft default), not measured on DOAC [C]

| item | adaptation | basis |
|---|---|---|
| canvas | 1080x1920, 9:16, your fps | production choice |
| safe zones | captions and title box inside top 12%, bottom 22%, sides 6% | `design/tokens.json` `safe_zones.vertical_9x16`; the measured caption band (57-74%) sits above the 78% line |
| caption cap height | scale R-CLP-15's 40-90 px (on a frame 1080 px high) by 1.78 for a frame 1920 px high: about 70-160 px | arithmetic on a measured value |
| payload word | 2-3x the connectives, size over weight, one or two red words per stack at most, one red shade throughout | R-CAP-14, R-CAP-25, R-CAP-26 [A] in trailers |
| shadow and timing | soft dark drop shadow on white text, no outline; each word whole on the spoken word, no slide or per-letter motion | R-CAP-30, R-CAP-33 [A] in trailers |
| numbers and quotes | glow numeral in a display face (R-CAP-22, [number-display](../../components/number-display/)); quote card (R-CAP-42, R-GFX-24, [quote-card](../../components/quote-card/)) | translated rules |

**Reframing a 16:9 source:** work from the UHD master: a full-height 9:16 window of 3840x2160 is 1215x2160 (no upscale); from 1920x1080 it is 607x1080, upscales 1.78x and looks soft. Prefer the speaker's single-camera angle over cropping a wide two-shot; cut to the other person when they talk. Keyframe the window to follow the face; re-place every caption per shot.

**From a locked trailer to a vertical cut:** DOAC's rule is unknown. Craft default: re-cut from the same edit, never crop the 16:9 master blind; keep picture order, hook words, the hit and the black; re-place stacks inside the safe zones.

## Three shorts from a long episode (condensed)

Full method: [shorts-9x16](../../playbooks/shorts-9x16.md#three-shorts-from-a-long-episode-step-by-step). Only the System 1 look is measured (B); count, excerpts, length and the 9:16 arithmetic are **Craft default (C)**. A short needs `words.json`, footage and a story sheet, not a finished episode.

1. **Count (C):** three, from three different stretches, no overlapping source time, no repeated claim, three different shapes (value, low point, contrarian claim).
2. **Candidates:** `tools/harvest_quotes.py` (below) finds, you choose: read the transcript, shortlist 6-8, run the Jenny test on each (R-STO-01 to R-STO-03 [B]).
3. **Length band (C):** 60-90 s, floor 45, ceiling 95; the one measured System 1 short is 92.1 s (B). Sum range lengths by script.
4. **Ranges:** one to four source ranges, each starting and ending on a word id, 2-3 frames padding, start mid-claim, no host intro, never shorten a vulnerable beat (R-CLP-12, R-QA-09, R-QA-10).
5. **Hook:** the guest's own words as the title box at frame 1, trimmed only from the ends (R-CLP-12 [B]; the box length is C).
6. **Reframe (C arithmetic, B rule):** `h = source height / zoom`, `w = h * 9 / 16` (even), `x = face_cx - w / 2`, `y = eye_y - 0.28 * h`, clamped. Tested ffmpeg crop commands: the playbook's "Reframe commands". Punch-ins 0.5-0.7 s (R-CUT-22 [A]).
7. **Captions:** as Part 1 steps 3-4 (R-CLP-14, R-CLP-15 [B]); build as an `overlays.json` with `"format": "9:16"` and `"frame": [1080, 1920]`, run `check_design.py --strict`, then the face check ([doac-captions-typography](../doac-captions-typography/SKILL.md)).
8. **Ending:** as Part 1 step 6 (R-CLP-13 [B]); if no host question follows, end on the guest's unfinished line (C).
9. **Record and validate:** one `variants/short-NN.json` per short ([schema](../../process/schemas/variants.json), [example](../../process/examples/variants.json)); `python3 process/validate.py <project>` checks every variant file and its word ids. Never run `qa/doac_qa.py` on a short; do the listen pass.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/harvest_quotes.py" words.raw.json --top 20 --out harvest.json --md harvest.md
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
python3 "$DOAC_PLAYBOOK/tools/overlays_to_captions.py" overlays.json -o captions.json
python3 "$DOAC_PLAYBOOK/tools/caption_clear.py" short.mp4 captions.json --every 5   # needs opencv-python
```

## Outputs

A 1080x1920 file, `variants/short-*.json` (one per short), a caption plan that passes `check_design.py` (format `9:16`), a note labelling Part 2 as adaptation.

## QA gates

One system, not a blend; Part 1 steps 1-7 hold (claim on frame 1, caption band and speaker colours, no split screen or blur fill, the 4.35 s overlay not an end card, asterisks); captions inside safe zones and never over a face. Do not run `qa/doac_qa.py` (trailers only) on a short.

## Common mistakes

- Averaging the two shorts (R-CLP-18); trailer pace or sound design on a short; quoting the adaptation table as DOAC measurements.
- The 16:9 end card on a vertical short (R-DEL-07).

## Evidence limits

Two shorts, one week; the copy is 608x1080 and the native master is not recoverable. No retention data. Hex values are visual estimates. Everything in Part 2 is tier C.
