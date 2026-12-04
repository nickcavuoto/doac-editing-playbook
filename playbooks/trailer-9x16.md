---
title: "Playbook: the 9:16 vertical version of a trailer (the ratios pass), an adaptation"
summary: "Re-cut a locked 16:9 trailer as a 1080x1920 vertical from the same edit: keep the story, order, ident time, hit and black; reframe every shot to a full-height window that follows the face; re-place every caption and graphic in the safe zones; then check, export and label it as an adaptation."
status: "working draft, unofficial independent study; Adaptation (craft default), not measured on DOAC"
evidence tier mix: "No vertical DOAC trailer was measured and the insider's 'ratios' pass is never defined, so the product is C. The reframing rule (full-height 9:16 window that follows the face, no split, stack, letterbox or blur fill) is B, measured on one vertical short. The story, ident timing, ending and loudness it preserves are A. Sizes and safe zones are C."
---

# Playbook: the 9:16 vertical version of a trailer

> **Adaptation (craft default), not measured on DOAC.** The insider names a final "ratios" pass that makes the aspect-ratio and format versions of the trailer, but gives no size, rule or example (R-ROL-02, R-DEL-08 [C]). No source measures a vertical trailer. This playbook assumes a 16:9 master and a 9:16 vertical cut from the same edit, as a production choice. Never present any number below as DOAC's.

**What you will make.** A 1080x1920 vertical trailer with the same story as the locked 16:9 trailer, plus a `variants/vertical-trailer.json` that records each shot's window and each caption's new position. If you want a stand-alone vertical interview excerpt instead, use [shorts-9x16](shorts-9x16.md); for stills use [carousels](carousels.md). Skills: [doac-shorts-9x16](../skills/doac-shorts-9x16/SKILL.md). Agent: [shorts-adapter](../agents/shorts-adapter.md). Process stage 14: [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md).

## Preconditions

1. The 16:9 trailer is locked (gate G3 passed) and its `cut-plan.json` is stamped. Do the vertical after the picture lock, not before (the agentic process forbids starting the 9:16 trailer before the picture lock).
2. The brief has the vertical opted in (`variant:vertical-9x16` in `coverage_decisions.json`; code e if tier C is not opted in).
3. You have the UHD source. A full-height 9:16 window of a 3840x2160 frame is 1215x2160 px and scales down to 1080x1920 with no upscale. From a 1920x1080 frame the window is 607x1080 and upscales 1.78x, which looks soft: use UHD, or choose tighter source shots.

## Step 1. Freeze what must not change

Evidence note: the 16:9 values named in this step are [A] or [B] on the cited ids. Carrying them unchanged into a 9:16 cut is [C], an adaptation: no vertical DOAC trailer exists, so no measurement says these values hold at 9:16.

Keep the picture order, the hook words, the ident time (11-24 s after a claim hook, 36-41 s after a value or demo hook), the value moment, the withheld item, the open-loop ending, the [near silence](../docs/00-start-here.md#near-silence-defined-once) before the name hit, the sub-bass hit and the black of 3-5 s (R-TRL-17, R-TRL-18, R-TRL-39, R-TRL-48 to R-TRL-54 [A]). Re-cut from the same edit; never crop the 16:9 master blind (the face often leaves the window). Hold the 16:9 cut rate (5-9 shots per 10 s, median shot 1.0-1.4 s, slower in the last 30 s) because the story depends on it; no measured vertical pace exists (R-CUT-01, R-TRL-40 [A] for 16:9).

## Step 2. Reframe each shot [B for the rule, C for the sizes]

| 16:9 shot | vertical treatment |
|---|---|
| guest talking head, single camera | full-height 9:16 window that follows the face; eyes about 28% from the top on mediums (R-CLP-17 [B]) |
| tight or emotional close-up | the same window, a little tighter; look-room on side-profile shots |
| wide two-shot | do not use as a wide: both people fit inside about 32% of the width. Crop to the speaker and cut to the other person when they talk (R-CLP-17); never stack top and bottom, split, letterbox or blur-fill the sides |
| host reaction cutaway | full-height window on the host; keep the guest's words on the host frame as in 16:9 (R-CAP-06 [A]) |
| B-roll, archive, stills | re-compose per shot: a window crop where the subject stays readable; a photo or card that needs its full width is centred on black (the episode body already shows photo cards on black, R-EPI-11), and every such exception is recorded in the plan [C] |
| letterbox thesis hook (actor trailers) | drop the bars; they exist to change the shape of a 16:9 frame (R-GFX-27, R-GFX-28) |
| punch-in or focus pull on one word | keep it, 0.5-0.7 s, as a tighter window or a keyframed scale; check the face stays in frame (R-CUT-22 [A]) |

Keyframe the window position to follow the face; avoid constant drift, move it only when the speaker moves. Record each shot's window (x, y, scale) in `variants/vertical-trailer.json`.

## Step 3. Re-place the captions [A rules, C placement]

Caption rules do not change: 1-4 lines, 2-4 words per line, payload 2-3x the connectives, one meaning per colour, whole-word pop, nothing over the face (R-CAP-07, R-CAP-08, R-CAP-14, R-CAP-33). What changes is the place: put each stack above or below the face, never over it, with a margin that covers the beard, neck and hair (the face-clearance check grows the face box by 15%). Keep every stack inside the safe zones in [`../design/tokens.json`](../design/tokens.json) `safe_zones.vertical_9x16`: top 12%, bottom 22%, sides 6% [C]. The measured vertical short puts captions at 57-74% of frame height, below the mouth (R-CLP-14 [B]), which is above the 78% line. Scale sizes by frame height (a 40-90 px cap height on a 1080 px frame becomes about 70-160 px on 1920). Re-place at every shot; the same-colour logic holds (guest white, host amber, one red). Components take a vertical size: author them at 1080x1920 ([graphics-and-components](graphics-and-components.md)).

## Step 4. Graphics

- Name idents, quote cards and number cards: re-author at 1080x1920; keep durations (single card 1.4-3.7 s; credential sequence 5.5-12 s) (R-GFX-09).
- Keep flashes, leaks and blurs at the same durations (R-GFX-33, R-LOOK-11).
- Skip graphics that depend on the wide frame: split screens (R-GFX-32), cinemascope windows (R-GFX-11), photo walls, unless a vertical layout still reads. Record each skip as code d or c in the coverage table with the reason.

## Step 5. Sound and ending

Use the locked mix: the same near silence (defined once in [00](../docs/00-start-here.md#near-silence-defined-once)), hit, boom and black. Loudness targets stay about -15 LUFS integrated with true peak at or below -0.5 dBTP (R-SND-37). Many viewers watch muted or listen away from the screen (R-SND-25), so the captions must carry the sense without the audio: that is a reason to keep the 16:9 caption share (60-70% of seconds) rather than thin it (R-CAP-02). End on the open loop, the hit and the black; there is no host message in the file unless your platform plan calls for one, and no episode end card (R-DEL-07). The point of the platform version is to send viewers to the full episode (R-DEL-08).

## Step 6. Check

1. `python3 tools/caption_clear.py vertical.mp4 captions.json` (needs `opencv-python`; also look at every turned or leaning shot, since Haar detection misses them).
2. `python3 qa/check_design.py overlays-vertical.json` with `format: 9:16` in the overlay file.
3. `python3 qa/doac_qa.py vertical.mp4 --mode current --thr 0.06`: the script is calibrated on 16:9 openings; read its loudness, black, boom and cut-rate lines, and treat any other line as a prompt to look.
4. A sound-off watch of the whole cut on a phone-sized preview: is the face in every frame, is every caption readable, is anything under the platform's interface? ([qa-and-review](qa-and-review.md)).
5. Export 1080x1920 at the master's frame rate ([export-and-delivery](export-and-delivery.md)). Label the file "adaptation" in the log.

## Common mistakes

- Cropping the 16:9 master blind so the face leaves the window or sits under a caption.
- Using the wide two-shot as a wide.
- Stacking two people top and bottom, or filling the sides with a blur.
- Leaving the stack in the 16:9 position, over the bottom interface.
- Writing a "ratios" value as if it were DOAC's.

## Evidence limits

No vertical trailer was measured. The only vertical evidence is two shorts from one week (a 608x1080 copy; native master not recoverable). Safe zones, sizes and window rules for B-roll are craft defaults.

Related: [trailer-16x9](trailer-16x9.md), [captions-and-typography](captions-and-typography.md), [editing-process](editing-process.md).
