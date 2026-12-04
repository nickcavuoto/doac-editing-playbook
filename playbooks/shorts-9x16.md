---
title: "Playbook: the 9:16 vertical short, start to finish"
summary: "Cut a vertical interview-excerpt short (about 90 s) the way the two measured DOAC-adjacent shorts were cut, then adapt it to 1080x1920 with clearly labelled craft defaults for safe zones, reframing a 16:9 two-shot and caption sizes."
status: "working draft, unofficial independent study"
evidence tier mix: "Part 1 is B: two measured shorts (System 1 clearly DOAC footage; System 2 not identified as DOAC footage and not to be averaged with it). Part 2 is Adaptation (craft default), not measured on DOAC, tier C. No vertical trailer was measured."
---

# Playbook: the 9:16 vertical short, start to finish

> Unofficial independent study. Only two vertical shorts were measured, from one week, so the numbers describe those files. Everything in Part 2 is an **Adaptation (craft default), not measured on DOAC**. Do not quote it as DOAC practice.

**What you will make.** A 9:16 interview-excerpt short of about 90 s (measured 92.1 s), cut from a finished episode or a locked trailer's source, with the claim on screen at frame 1, fast cutting, speaker-coded captions and an overlay that points to the full episode. Detail: [13 Clips and shorts](../docs/13-clips-and-shorts.md), Parts B-D; recipe [Story Recipe 8](recipes.md).

## Decide which system you are matching (do not blend)

| | System 1: interview excerpt (use this) | System 2: tips short (caption style and bug only) |
|---|---|---|
| source | 92.1 s, 24 fps, 608x1080 copy (native master size unrecoverable) | 67.2 s, 30 fps; speaker and set not identified as a DOAC episode; footage looks smoothed |
| shots | about 46 shots, 29.3 cuts per minute (a lower bound) | 3 shots, 1.8 cuts per minute |
| captions | five treatments, speaker-coded | yellow #F2FC21 all-caps with a 3 px black outline, 1-3 words |
| brand | none at frame 1; 4.35 s "Watch Now" overlay at the end | persistent "THE DIARY OF A / CEO" bug top-left (x 14-31%, y 15-20%) |
| open and end | mid-claim title box; host's unanswered question | title box; ends mid-clause; empty description |
| rules | R-CLP-12 to R-CLP-17 | R-CLP-18 |

Both are tier B (one file each). Averaging them, or using System 2 as evidence of how DOAC shoots interviews, is wrong (R-CLP-18). There is no measured vertical trailer; the "ratios" pass is never defined, so write no value for it (R-ROL-02, R-DEL-08 [C]).

## Part 1. Measured steps (System 1) [B]

1. **Start mid-claim with the claim already on screen** as a title box on frame 1: black rounded rectangle, white caps, last word in rose (about #E06C7C, visual estimate). No bumper, no logo, no host intro (R-CLP-12).
2. **Reframe every shot as a full-height 9:16 window that follows the face:** eyes about 28% from the top on mediums, a tighter punch-in for emphasis and reactions, look-room on side-profile shots. No split screen, no stacked two-up, no letterbox, no blurred-background fill (R-CLP-17).
3. **Code the speaker by caption colour:** guest white, host amber-yellow (about #F2C14B, estimate); guest accent words rose (about #E06C7C) with one cyan and one cream. Place captions below the mouth (y 57-74% of the frame height), never over the face (R-CLP-14). The same colour logic runs in the trailers (R-CAP-24, R-CAP-28 [A]).
4. **Mix five caption treatments inside the short:** the title box; one big word per beat; a cumulative phrase build; a serif-italic emphasis word at about 1.5x; a small two-line subtitle over B-roll. Show 1-4 words at a time, changing every 0.15-0.5 s, cap height 40-90 px on a frame 1080 px high (the measured file is 608x1080, so 1080 is its height, not its width) (R-CLP-15).
5. **Cut fast:** mean shot 2.0 s, longest 5.7 s. Use host reaction close-ups as rhythm (12 of 46 shots, mean 2.0 s); a host reaction sits within 5 shots of any host question (rule of thumb from this one file). Use treated stills or cut-outs as B-roll that picture the noun within 0.5 s (R-CLP-16).
6. **End on the host's unanswered question** over the guest listening, then a 4.35 s overlay burned over live picture: "Watch Now", the show logo, the show title and the Apple Podcasts, YouTube and Spotify icons. It is an overlay, not an end card (R-CLP-13). Delivery: 9:16 with its own end treatment, not the episode end card (R-DEL-07).
7. **Swear words:** asterisk them inside every caption (R-CAP-41 [A]) and upload privately first to see whether the platform flags the audio (R-DEL-06).
8. **Audio:** measured -17.5 LUFS (LRA 2.3) and -15.0 (LRA 6.3) on the two shorts (the short rows of the delivered-files table in [`../reference/sound-and-music.md`](../reference/sound-and-music.md), platform copies; R-SND-41 is the Clips rule, not a short rule). No other sound facts exist.

## Part 2. Adaptation (craft default), not measured on DOAC [C]

These steps translate the measured rules to a 1080x1920 canvas. Use them when you build your own short; label them as adaptation in your notes.

| item | adaptation | basis |
|---|---|---|
| canvas | 1080x1920, 9:16, your fps (24, 25 or 30) | production choice |
| safe zones | keep captions and the title box inside top 12%, bottom 22%, sides 6% | `design/tokens.json` `safe_zones.vertical_9x16`; craft default (platform UI covers the edges). The measured caption band y 57-74% sits above the bottom 22% line (78%) |
| caption cap height | scale R-CLP-15's 40-90 px (on a frame 1080 px high) by 1.78 for a frame 1920 px high: about 70-160 px | arithmetic on a measured value |
| caption position | band at 57-74% of frame height, below the mouth, centred or on the empty side | R-CLP-14 held proportionally |
| payload word | 2-3x the connectives, size over weight; one or two red words at most per stack, one red shade throughout | R-CAP-14, R-CAP-25, R-CAP-26 [A] in trailers |
| shadow | soft dark drop shadow on white text, no outline (outline only on display words) | R-CAP-30 [A]; the tips short outlines, treat that as System 2 |
| word timing | each word appears whole on the spoken word, no slide or per-letter motion | R-CAP-33 [A] in trailers; the short's 0.15-0.5 s change rate is B |
| number display | money or a multiplier as a glow numeral in a display face, larger than the text | R-CAP-22; component [`../components/number-display/`](../components/number-display/) |
| quote card | the other party's words in large white curly-quoted type at centre | R-CAP-42, R-GFX-24; component [`../components/quote-card/`](../components/quote-card/) |

### Reframing a 16:9 source to 9:16

1. Work from the UHD master. A full-height 9:16 window of a 3840x2160 frame is 1215x2160 px, so it scales down to 1080x1920 (no upscale). From a 1920x1080 frame the window is 607x1080 and you upscale 1.78x, which looks soft; use UHD or choose tighter source shots.
2. Prefer the single-camera angle of the speaker over cropping a wide two-shot. A wide two-shot places both people inside 32% of its width in a 9:16 window: crop to the speaker and cut to the other person when they talk. Never stack two people top and bottom, never split, never letterbox, never blur-fill the sides (R-CLP-17 measured).
3. Keyframe the window position to follow the face (eyes near 28% from the top on mediums). Hold punch-ins to 0.5-0.7 s on one word (R-CUT-22 [A], trailers).
4. Re-place every caption per shot; check with `python3 tools/caption_clear.py short.mp4 captions.json` that no box overlaps a face (needs opencv-python).

### From a locked trailer to a vertical cut (the "ratios" pass)

DOAC's own rule is unknown (no source defines it). A craft default: re-cut from the same edit, not by cropping the 16:9 master blind. Keep the picture order, the hook words, the sub-bass hit and the black. Re-place the stacks inside the safe zones and drop the letterbox.

## Three shorts from a long episode (step by step)

Use this when the request is "turn this episode into three vertical shorts". **What is measured and what is not.** Only one interview-excerpt short was measured (System 1, tier B), so what a short looks like at frame 1, how it is reframed, captioned and ended is B (R-CLP-12 to R-CLP-17). How DOAC picks excerpts, how many it makes and how long they may be is not measured anywhere; those parts are **Craft default (C)** and are labelled below. You do not have to cut the whole episode first: a short needs the transcript with word times, the source footage and a story sheet, not a finished episode (process stage 14 reads `words.json`, `story-plan.json` and the source; stages 4-8 of the episode body are not prerequisites).

| step | do | evidence |
|---|---|---|
| 1 count | Make three. They must be three different stories from three different stretches of the episode: no overlapping source time, no repeated claim, none re-using the trailer's hook line. A fourth only if it is a different shape from the other three | C |
| 2 find candidates | `python3 tools/harvest_quotes.py words.raw.json --top 20 --out harvest.json --md harvest.md` ranks windows as hook, value, low point, lift and loop candidates. It is a finder, not a chooser: read the whole transcript yourself, shortlist 6-8 passages, and run the Jenny test on each: what does an ordinary viewer gain? (R-STO-01, R-STO-02, R-STO-03). Input format: [script-and-quote-harvesting](script-and-quote-harvesting.md) | B for the test, C for the shortlist size |
| 3 choose three | Pick passages that are self-contained (claim, reason or story, payoff, and they still make sense without the host's question), that hold a claim you can put in a title box, and that differ in shape: for example one skill or value, one low-point story, one contrarian claim. Prefer an excerpt where the host's next question follows the answer, because the measured ending uses it (step 8) | C |
| 4 length band | Aim for 60-90 s per short; floor 45 s, ceiling 95 s. The one measured System 1 short is 92.1 s (about 46 shots; mean shot 2.0 s, longest 5.7 s). The other measured short is 67.2 s and belongs to System 2, so it is not a second data point for System 1. A platform's maximum length changes and was not measured: check the platform's current limit before you lock. Compute the length from the source ranges by script (sum of `src_end - src_start` in the variant file), never by eye | C for the band, B for 92.1 s |
| 5 mark ranges | A short is one to four source ranges, each starting and ending on a word id from `words.json` (the schema file; the harvest used the raw one), padded 2-3 frames on a word boundary. Start mid-claim, with no host intro; join ranges on an angle change; trim filler only where the meaning is untouched, and never shorten a vulnerable beat for pace (R-CLP-12, R-CLP-16, R-QA-09, R-QA-10). Write each short as `variants/short-01.json`, `short-02.json`, `short-03.json` ([schema](../process/schemas/variants.json), [example](../process/examples/variants.json)) | B, C for padding |
| 6 hook | The claim is on screen as a title box at frame 1 while the guest is already speaking: black rounded rectangle, white caps, last word in the rose accent (R-CLP-12). Use the guest's own words, trimmed only by removing words from either end, never reworded. The title-box length is not measured; keep it to about three lines. No bumper, logo or host intro | B (box), C (length) |
| 7 reframe to 9:16 | See "Reframe commands" below: a full-height 9:16 window per shot that follows the face, eyes about 28% from the top on mediums, tighter for emphasis and reactions, look-room on profiles (R-CLP-17). Cut to the host's reaction for rhythm (12 of the 46 measured shots) and keep punch-ins to 0.5-0.7 s on one word (R-CUT-22) | B (window), A (punch-in length), C (arithmetic) |
| 8 captions | Guest white, host amber, accent words rose, in the band y 57-74% of frame height, below the mouth, never over the face (R-CLP-14). Mix the five treatments, 1-4 words changing every 0.15-0.5 s (R-CLP-15). Asterisk swear words (R-CAP-41). Build the captions as an `overlays.json` with `"format": "9:16"` and `"frame": [1080, 1920]`, check it with `python3 qa/check_design.py overlays.json --strict`, then prove the render with `tools/overlays_to_captions.py` and `tools/caption_clear.py` ([captions-and-typography](captions-and-typography.md) Step 9) | B, C for the 1920 sizes |
| 9 ending | End on the host's unanswered question over the guest listening, then a 4.35 s overlay burned over live picture: your own show name, your own logo and the platform icons you use, with a "watch the full episode" line (R-CLP-13, R-DEL-07). It is an overlay, not an end card. If no host question follows your excerpt, do not invent one: end on the guest's own unfinished line and hold the listening shot for the overlay (an unmeasured craft default) | B, C for the fallback |
| 10 sound and delivery | Speech only; level in the measured band (-17.5 and -15.0 LUFS on the two shorts), no trailer sound design. Upload privately first to see whether the platform flags the audio (R-DEL-06). Run `python3 process/validate.py <project>` (checks every `variants/short-*.json` and that its word ids exist) and the listen pass: an agent cannot hear. Do not run `qa/doac_qa.py` on a short | B, C |

### Worked plan for a 96-minute episode (fictional numbers, Craft default)

| short | shape | where it comes from | target length | claim on frame 1 | ending |
|---|---|---|---|---|---|
| short-01 | value: claim, three-step how, payoff | one answer near minute 20 | 60-75 s | the guest's rule in their own words | the host's follow-up question over the guest listening, then the overlay |
| short-02 | low point: the cost, then the turn | a story answer near minute 55 | 75-90 s | the line where the cost lands | the host's question that opens the next topic |
| short-03 | contrarian claim and its proof | a short answer plus one proof line near minute 80 | 60-90 s | the contrarian sentence | the host's challenge, unanswered |

The three do not overlap, differ in shape, and each can be watched without the others.

### Reframe commands (adaptation, Craft default C; the window rule is B)

For each shot choose a window of height `h` pixels in the source (the whole source height for a medium, less for a punch-in or a close-up). The 9:16 window is `w = h * 9 / 16` wide (round to an even number: 1216 for a 2160 px source). Put it at `x = face_centre_x - w / 2` and `y = eye_y - 0.28 * h`, clamped inside the frame. Read the face centre and the eye line from a frame grab (`ffmpeg -ss <time> -i episode.mov -frames:v 1 frame.png`). Then cut the shot:

```bash
# medium on a 3840x2160 source: window 1216x2160 at x=892 (face centre 1500), no upscale
ffmpeg -ss <src_in> -t <length> -i episode-uhd.mov -vf "crop=1216:2160:892:0,scale=1080:1920:flags=lanczos,fps=25" -an shot-01.mp4
# punch-in: window 912x1620 at x=1044, y=380 (eyes at 28% of 1620), scaled up 1.19x
ffmpeg -ss <src_in> -t <length> -i episode-uhd.mov -vf "crop=912:1620:1044:380,scale=1080:1920:flags=lanczos,fps=25" -an shot-02.mp4
```

Record each window as `crop: {x, y, w, h}` in `variants/short-NN.json` so the choice is checkable. Join the shots in your editor with the speech audio (`-an` above drops it per shot; cut the audio once from the source ranges), or concatenate the files with ffmpeg's concat demuxer. To move the window inside a shot, keyframe `x` in your editor; avoid constant drift and move only when the speaker moves. From a 1920x1080 source the window is 607x1080 and upscales 1.78x: prefer UHD, or choose tighter shots. A wide two-shot puts both people inside 32% of a 9:16 window: crop to the speaker and cut to the other person when they talk.

### What a `variants/short-NN.json` holds

[`../process/schemas/variants.json`](../process/schemas/variants.json) (example [`../process/examples/variants.json`](../process/examples/variants.json)): `product` (`short`, `clip`, `vertical-trailer`, `carousel`), `id`, `system` (1 or 2 for a short), `tier` (the lowest tier it depends on), `adaptation` (true whenever any part is craft default), `fps`, `size`, `duration_s`, `source[]` (range id, `src_start`, `src_end`, `first_word`, `last_word`), `hook` (claim and the Jenny line), `shots[]` (start, end, `src_in`, speaker, framing, `crop`), `captions` (the overlay and captions files, the band), `end_treatment`, `labels` (which parts are measured and which are craft default) and `why`. `python3 process/validate.py <project>` validates every file named `short-*.json`, `clip-*.json`, `carousel-*.json` or `vertical-trailer.json` in `<project>/variants/`, and reports a word id that is not in `words.json`.

## Checks

- [ ] One system, not a blend (R-CLP-18).
- [ ] The claim is on screen on frame 1 (R-CLP-12).
- [ ] Captions below the mouth, in safe zones, never over a face; guest white, host amber (R-CLP-14).
- [ ] No split screen, stacked two-up, letterbox or blur fill (R-CLP-17).
- [ ] Ends on the host's unanswered question plus a 4.35 s overlay, not an end card (R-CLP-13).
- [ ] Swear words asterisked (R-CAP-41).
- [ ] Three shorts: no overlapping source time, three different shapes, each variant file valid (`process/validate.py`), each length computed by script and inside the band you set (a craft default).

## Common mistakes

- Averaging the two shorts into one template (R-CLP-18).
- Putting trailer pace or trailer sound design on a short; the measured short has none of that evidence.
- Quoting the adaptation table as DOAC measurements.
- Using the 16:9 end card on a vertical short (R-DEL-07).

## Evidence limits

Two shorts, one week, the downloaded copy is 608x1080 and the native master is not recoverable. No retention data. Everything in Part 2 is a craft default and is labelled C.
