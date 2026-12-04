---
title: "Playbook: captions and typography (the word-stack system)"
summary: "Build DOAC-style burned captions from a transcript with word times: decide where captions go, set one meaning per colour, size payload words against connectives, place each stack beside the face, time the word-pop and the blur-resolve against the cut, and check face clearance."
status: "working draft, unofficial independent study"
evidence tier mix: "Layout, case, size ratio, colour meaning, word-pop timing and shot-cut timing are A (measured on 2-6 openings). Documentary-format timing, dictionary card, full-frame card and burned subtitles are B (one clip each). The font families are unknown, so every font name is C; palette-by-topic is C. No source shows the caption build inside DOAC's own tools."
---

# Playbook: captions and typography

> Unofficial independent study. DOAC's real typefaces are not identified by any source; this playbook uses open-licence stand-ins and says so. Hex values are estimates read from compressed video. Copy the psychology of the system, not one template (R-CAP-50, tier B).

**What you will make.** A caption layer for a 16:9 trailer or a vertical cut: one stack per spoken thought, built word by word, placed beside the face, coloured by meaning, with a few special treatments (host question, dictionary card, quote, number). The full chapter with every measured value is [07 Captions and typography](../docs/07-captions-typography.md); the rule ledger is [`../reference/captions-and-type.md`](../reference/captions-and-type.md); the skill is [doac-captions-typography](../skills/doac-captions-typography/SKILL.md); the agent is [caption-designer](../agents/caption-designer.md).

## Inputs

- The locked picture (captions come after the cut, not before) and `words.json` with word times (the process schema; `tools/transcript_tools.py` writes `words.raw.json` and `process/words_convert.py` converts it; see [03](../docs/03-inputs-and-ingest.md) and [script-and-quote-harvesting](script-and-quote-harvesting.md#tools)).
- The story sheet (which word is the payload of each hook) and the era: 2024-26 current or 2022 legacy.
- A face-position pass for each shot (or a face-detection run) so each stack can be placed on the empty side.
- Open-licence fonts: `python3 tools/fetch_fonts.py` fetches stand-ins (Inter for body, Instrument Serif or Lora for reflective words, Oswald or Bebas Neue for friction words, JetBrains Mono for typed stamps). Never ship font files.

## Step 1. Decide whether to caption at all [A] (R-CAP-01)

| format | captions | rule |
|---|---|---|
| 2022 legacy, bumper first | none | R-CAP-01 [A] |
| 2024-26 guest-led trailer | guest talking-head stretches, 60-70% of trailer seconds | R-CAP-01, R-CAP-02, R-CAP-04 [A] |
| news or interpreted interview, chronological | about 95%, burned subtitles over archive | R-CAP-02 [A], R-CAP-45 [B] |
| episode body | none burned in; rely on auto captions | R-EPI-10, R-DEL-04 [B] |

Expect more text in the hook than in the proof section of the trailer, but do not force a caption-free ending (R-CAP-03 [B]).

## Step 2. Fix the palette: one meaning per colour [A]

| colour | meaning | rule |
|---|---|---|
| white | the speaker's words | R-CAP-24 |
| red | the one emotional or friction word of a stack. One red SHADE (a single colour token) for the whole episode, not one red word per episode; at most 1-2 red words per stack | R-CAP-25, R-CAP-26 |
| green with glow | positive, hopeful or solution words; numbers in dollar or multiplier moments | R-CAP-27, R-CAP-22 |
| yellow or amber | the interviewer's own words, same layout as the guest | R-CAP-28 |

Heavy or grave topic: restrained palette (white, red, host yellow). Energetic or light topic: a broader palette (magenta, cyan, green, rose) [C] (R-CAP-29, reader inference). Write the palette into `brief.json` before you caption.

## Step 3. Choose fonts by class, not by name [C] (R-CAP-17)

| class | used for | rule |
|---|---|---|
| heavy neo-grotesque sans, thin to black, with italics | body captions | R-CAP-16 [A] |
| high-contrast serif, lowercase or caps | reflective, feeling or slow words | R-CAP-20 [A] |
| distressed condensed stencil or slab | friction, violence, effort words, red or white | R-CAP-21 [A] |
| a separate display face | numbers and money, larger than the text around them | R-CAP-22 [A] |
| a themed face for one keyword or title, then dropped | a visual genre in the content | R-CAP-23 [A] |
| italics | function words, trailing words, one lean-in word | R-CAP-19 [A] |

Test every font choice by overlaying it on a 720p frame of the reference.

## Step 4. Set case, size and weight [A]

Write connectives in lowercase and the payload word in uppercase, a serif or italic (R-CAP-13). Size the payload 2-3x the connectives; 1.7x is the low end and about 4x is for a single shouted word (R-CAP-14, all within about 15% because measured by eye at 720p). Where size cannot carry emphasis, weight or colour does (R-CAP-15 [B]). Mix weights inside a phrase: light or regular connectives, black keyword (R-CAP-18).

## Step 5. Build and place the stack [A] (R-CAP-07, R-CAP-08)

1. One stack is 1-4 lines (5 at most), 2-4 words per line.
2. Place it beside the face on the empty or dark side; re-place it for every shot. Face left, text right; face right, text left.
3. When the speaker is left of centre start the block at about 55-60% of frame width, about a third of the frame wide; for a guest facing left use the upper right (x 50-95%, y 8-35%) [B] (R-CAP-09).
4. Never over the eyes, mouth or face. A stack may cross the torso or chin only on host or wide shots.
5. Text behind the subject through a matte, a full-frame text card for one claim (about 1.5 s) and text in the black bands of a 2.4-2.8:1 letterbox are special moments, each B (R-CAP-10, R-CAP-11, R-CAP-12). Component: [`../components/word-stack-caption/`](../components/word-stack-caption/).

## Step 6. Time it [A]

| event | timing | rule |
|---|---|---|
| word-pop | each word appears whole, absent one frame and present the next, on the spoken word; about 3 words per second; no scale, slide or per-letter motion | R-CAP-33 |
| first word of a new shot | on the first frame of that shot | R-CAP-34 |
| stack exit | removed on the shot cut; if the shot does not change, defocus the old stack in 2-3 frames while the next word pops | R-CAP-38 |
| blur-resolve (emphasis words, serif words, numbers, one whole stack) | 4-12 frames; 15-20 frames only for a quiet opener | R-CAP-35 |
| trailing-off line | trailing words stay blurred as a held gradient (8+ frames) | R-CAP-36 |
| documentary format | blur-resolve is the default entrance, 8-10 frames (0.35-0.4 s); exit is an opacity fade of 0.4-0.5 s with no blur | R-CAP-37 [B] |
| quiet confession opener | whole 3-line stack on frame 1, held about 3.8 s | R-CAP-39 [B] |
| emotion | hard pops for energy; slow fades or blur for sadness; one keyword for a sad beat | R-CAP-40 [B] |

## Step 7. Style [A]

Soft dark drop shadow on all white caption text, about 3-4 px, no outline (outlines belong to display words only) (R-CAP-30). Glow on neon keywords; red and yellow stay flat (R-CAP-31). A red slab behind a keyword is a highlighter, seen in one clip only [B] (R-CAP-32).

## Step 8. Caption by shot type [A]

| shot | caption | rule |
|---|---|---|
| guest talking head | stack on the empty side, word-synced | R-CAP-04, R-CAP-07 |
| host reaction while the guest speaks | the guest's words, low, on the host's frame | R-CAP-06 |
| host asks | the host's words in amber, guest layout; the opening question gets a plain blur-in caption beside the host's face | R-CAP-28, R-CAP-46 [B]; [`host-question-caption`](../components/host-question-caption/) |
| voice-over ident over B-roll | the VO words, one clip per clause; hold one stack across rapid clips | R-CAP-43 |
| quoted phrase | curly quotation marks, italic serif or large sans | R-CAP-42 |
| concept being defined | dictionary card, about 1.7 s, on the right over the defocused speaker | R-CAP-44 [B]; [`dictionary-card`](../components/dictionary-card/) |
| swear word | asterisks inside the caption | R-CAP-41 |
| pure B-roll, silent reaction, fade, flash, guest-listening hold before black, shots under about 0.5 s | none | R-CAP-05, R-CAP-04 |

## Step 9. Justify and check

Write a one-line reason for each text choice and delete the choice if you cannot (R-CAP-49 [B]). Run `python3 qa/check_design.py overlays.json` for component-level checks (payload scale, red count, durations, and the stack column against the face boxes in the plan), then the render-level face check below.

### Face check: the `captions.json` format and the overlap rule

`tools/caption_clear.py video.mp4 captions.json [--every 5] [--margin 0.15]` confirms on the rendered video that no caption box overlaps a detected face (R-CAP-07, R-CAP-08). It needs `pip install opencv-python`.

`captions.json` is a list with one box per caption, in the pixels of the rendered video frame:

```json
[{"start": 0.0, "end": 0.96, "bbox": [1077, 225, 1526, 269]}, {"start": 0.96, "end": 1.96, "bbox": [1079, 221, 1498, 269]}]
```

`start` and `end` are seconds on the video timeline; `bbox` is `[x0, y0, x1, y1]`. Extra keys such as `id` are ignored. Example file: [`../process/examples/captions.json`](../process/examples/captions.json).

The rule: the script reads every 5th frame (0.2 s at 25 fps) that lies inside a caption's span, finds frontal faces with OpenCV's Haar detector on a 640 px wide copy, grows each face box by 15 percent on every side, and fails (exit 1) on any overlap with an active caption box, however small. It prints `frames checked N, overlaps M` and one `OVERLAP t=... caption=... face=...` line per hit. The detector misses turned, tilted and small faces, so look at every flagged shot and at every shot where the guest leans: a clean run is not proof.

To make `captions.json` from the overlay plan instead of measuring boxes by hand, run `python3 tools/overlays_to_captions.py overlays.json -o captions.json` (add `--scale-to WxH` when the video is not the plan's frame size). It renders each caption overlay on a transparent background, measures the box around every visible pixel at three sample times near the end of the overlay's span, and writes the union. Needs Chrome and ffmpeg; about one second per render. Components other than the caption components are skipped unless you pass `--components all`.

## Vertical captions (adaptation, tier C)

Scale sizes by frame height and use the safe zones in [`../design/tokens.json`](../design/tokens.json): top 12%, bottom 22%, sides 6% kept clear; the measured short places captions at 57-74% of frame height, below the mouth (R-CLP-14 [B]). See [shorts-9x16](shorts-9x16.md) and [trailer-9x16](trailer-9x16.md).

## Common mistakes

- Captions over the face when the guest leans; always re-place per shot.
- A second red shade in the same episode, or green used for anything but hope and money.
- Per-letter or sliding animation instead of the whole-word pop.
- Three or more red words in a stack; payload only 1.2x the connectives.
- Captioning a silent host reaction or the final guest-listening hold.
- Naming a font as DOAC's.

## Evidence limits

No source identifies DOAC's fonts, shadow values or caption tool. Caption share is measured on six 2024-26 openings and two caption-free 2022 ones. Outside rebuild values for Premiere and After Effects (chapter 07, "Outside rebuild") are one editor's settings, tier C, and are not DOAC's.

Related: [trailer-16x9](trailer-16x9.md), [graphics-and-components](graphics-and-components.md), [carousels](carousels.md), [recipes](recipes.md).
