---
name: doac-captions-typography
description: "Word-stack captions and typography for a DOAC-style trailer or short. Use when the user says: add captions, word-by-word captions, caption style, colour the captions, red word, host question caption, payload word, blur-in, fonts for the captions, text over the face, where do captions go, swear word asterisks, quote marks. Covers placement beside the face, case, size ratio 2-3x, colour by meaning, word-pop timing, blur-resolve 4-12 frames, shadow not outline."
title: "Skill: doac-captions-typography (word-stack captions, colour meaning, timing)"
summary: "Burn in captions for the trailer and shorts: decide whether to caption at all, set coverage 60-70% of seconds, choose one meaning per colour, pick fonts by class, place a 1-4 line stack beside the face, pop each word on its frame, resolve emphasis words in 4-12 frames, and step aside where text should."
status: "working draft, unofficial independent study"
evidence tier mix: "Placement, colour meaning, size ratio, timing and shadow rules are A (six of eight measured openings carry captions, all 2024-26). Documentary subtitles, blur exits and entrance-speed rules are B. Font families are guesses (C) and outside-rebuild values are tier C, not DOAC's."
---

# doac-captions-typography

Unofficial independent study. Distils chapter [07 Captions and typography](../../docs/07-captions-typography.md). Agent role: caption-designer (caption part of `overlays.json`, stage 6). Components: [`../../components/word-stack-caption/`](../../components/word-stack-caption/), [`../../components/host-question-caption/`](../../components/host-question-caption/). Check with `python3 qa/check_design.py overlays.json` and the face check described under "Face check and `captions.json`" below. Graphics are in [doac-graphics-components](../doac-graphics-components/SKILL.md). Frame counts below are at 25 fps (1 frame = 40 ms). Playbook: [captions-and-typography](../../playbooks/captions-and-typography.md).

## Inputs

The locked picture cut and shot list, `words.json`, the era, a palette decision (restrained for heavy topics, broad for light, craft default R-CAP-29 [C]), installed fonts.

## Steps

1. **Decide whether to caption.** 2024-26 openings caption the guest talking-head stretches [A] (R-CAP-01). The two 2022 openings have none; add none in the legacy look.
2. **Set coverage.** Standard guest-led trailer: text on 60-70% of seconds. About 95% only for a chronological documentary-style cut with burned subtitles [A] (R-CAP-02). Caption every stretch where the guest speaks to camera (R-CAP-04); do not force a caption-free ending (R-CAP-03 [B]).
3. **One meaning per colour [A]:** white is the speaker (R-CAP-24); red is the one emotional or friction word of a stack; use one red shade (a single colour token) for the whole episode, not one red word per episode, and at most one or two red words per stack (R-CAP-25, R-CAP-26; [07 step 3](../../docs/07-captions-typography.md)); green with glow is hope, solution or money (R-CAP-27); yellow or amber is the interviewer's own words on the same layout (R-CAP-28). Do not rotate colours for variety. Hex values in the chapter are estimates from compressed video; describe, do not copy.
4. **Pick fonts by class, not name** [C] (R-CAP-17): heavy neo-grotesque with full weight range and italics for body (R-CAP-16); high-contrast serif for reflective words (R-CAP-20); distressed condensed stencil or slab for friction and effort words (R-CAP-21); a separate display face for numbers and money (R-CAP-22); a themed face for a genre keyword, then drop it (R-CAP-23); italics for function and trailing words (R-CAP-19). Use open-licence fonts only: Inter, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue. Never ship font files; DOAC's real families are unknown.
5. **Case, size, weight [A]:** connectives lowercase, payload word uppercase, serif or italic (R-CAP-13); payload 2-3x the connectives (1.7x low end, about 4x for one shout word, plus or minus 15%) (R-CAP-14); mix weights inside a phrase (R-CAP-18); where size cannot carry emphasis use weight or colour [B] (R-CAP-15).
6. **Build and place the stack [A]** (R-CAP-07): 1-4 lines (5 at most), 2-4 words per line, beside the face on the empty or dark side, re-placed per shot; face left means text right. Never over the eyes, mouth or face (R-CAP-08); a stack may cross the torso or chin only on host or wide shots. Text behind the subject only for special moments [B] (R-CAP-10).
7. **Word-pop timing [A]** (R-CAP-33): each word appears whole in one frame on the spoken word; no scale, slide or per-letter animation; about 3 words per second. A documentary cut may build a phrase at a time.
8. **Time against the cut [A]** (R-CAP-34, R-CAP-38): first word of a new shot on that shot's first frame; remove the stack on the shot cut; where the shot does not change, defocus the old stack in 2-3 frames as the next word pops.
9. **Blur-resolve [A]** (R-CAP-35): for emphasis words, serif words, numbers or one stack, resolve in 4-12 frames; 15-20 frames only for a quiet opener; hold trailing words blurred when a line trails off (8+ frames, R-CAP-36). Documentary format: 8-10 frames in, opacity fade out 0.4-0.5 s (R-CAP-37 [B]).
10. **Match speed to emotion [B]** (R-CAP-40, R-CAP-39): hard pops for energy; slow fades or blur for sadness; a quiet confession opener may hold the whole 3-line stack on frame 1 for about 3.8 s while footage and caption blur to sharp over 0.6-0.8 s.
11. **Style:** soft dark drop shadow (about 3-4 px, offset down-right) on all white text, no outline; outlines only on display words (R-CAP-30). Glow on neon keywords, keep red and yellow flat (R-CAP-31). Highlighter slab behind a keyword is Pearlman only (R-CAP-32 [B]).
12. **By shot type:** host reaction cutaway keeps the guest's words on the host frame (R-CAP-06); when the host speaks, caption the host's words in the host colour with the guest layout (R-CAP-28), opening question blur-in beside the host (R-CAP-46 [B]); VO ident over B-roll captions the VO words one clip per clause (R-CAP-43).
13. **Step aside [A]** (R-CAP-05, R-CAP-04): no captions on pure archive or B-roll without VO, silent host reactions, fades, black and white flashes, the guest-listening hold before black, or shots under about 0.5 s.
14. **Special text:** dictionary card about 1.7 s ([`../../components/dictionary-card/`](../../components/dictionary-card/), R-CAP-44 [B]); full-frame text card about 1.5 s (R-CAP-11 [B]); text in letterbox bands (R-CAP-12 [B], [`../../components/letterbox-bars/`](../../components/letterbox-bars/)); curly quotes on quoted phrases (R-CAP-42); asterisk swear words S**T, F**K (R-CAP-41 [A]); burned subtitles only for an interpreted, archive-heavy interview (R-CAP-45 [B]).
15. **Justify each text choice in one line or delete it** [B] (R-CAP-49). Copy the psychology, not one template (R-CAP-50).

## Face check and `captions.json`

`tools/caption_clear.py` is the only automatic proof that no caption covers a face (R-CAP-07, R-CAP-08); it needs `pip install opencv-python`. Full format, rule and limits: [playbook step 9](../../playbooks/captions-and-typography.md#step-9-justify-and-check).

`captions.json` is a list with one entry per caption box, in the pixels of the rendered frame (not the preview size): `start` and `end` in seconds, `bbox` as `[x0, y0, x1, y1]`; extra keys are ignored. Example: [`../../process/examples/captions.json`](../../process/examples/captions.json).

```json
[{"start": 0.0, "end": 0.96, "bbox": [1077, 225, 1526, 269]}]
```

**Overlap rule.** Every 5th frame inside a caption's span (`--every 5`), frontal faces by OpenCV's Haar detector on a 640 px copy, each face box grown 15% (`--margin 0.15`); any overlap, even one pixel, prints `OVERLAP t=... caption=... face=...` and exits 1. The detector misses turned, tilted and small faces, so a clean run is not proof: look at every turned shot and every flagged shot yourself.

**Making it from the plan.** The plan has props, not pixel boxes:

```bash
python3 "$DOAC_PLAYBOOK/tools/overlays_to_captions.py" overlays.json -o captions.json    # add --scale-to 1080x1920 if the video size differs
python3 "$DOAC_PLAYBOOK/tools/caption_clear.py" video.mp4 captions.json --every 5
```

It renders each caption overlay on a transparent plate at three times near the end of its span and writes the union box (needs Chrome and ffmpeg). `qa/check_design.py` also checks face clearance from the `face` boxes in the plan's `shots`; the render check is the second, independent look.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
```

## Outputs

The caption section of `overlays.json` (validated by `qa/check_design.py`), a font and palette note labelling stand-in fonts as stand-ins, rendered stacks.

## QA gates

Caption decision matches the era; every stack beside the face and re-placed per shot; 1-4 lines of 2-4 words; payload 2-3x; each word whole on one frame; first word on first frame of a shot; blur-resolves 4-12 frames; one red shade per episode and at most 1-2 red words per stack; same shadow on all white text; swear words asterisked; no captions on archive, reactions, fades or the final hold; a one-line reason per choice. Run `python3 qa/check_design.py overlays.json --strict`.

## Common mistakes

- Assuming DOAC captions every opening (two of eight have none, R-CAP-01); text over the face (R-CAP-08); outlining body captions (R-CAP-30).
- Animating the default caption by scale, slide or per letter (R-CAP-33).
- Presenting Inter, Lora, Playfair, Montserrat or any family as DOAC's confirmed font (R-CAP-17).
- Using an outside tutorial's shadow, blur or highlighter values as DOAC's.

## Evidence limits

Font families are unresolved; hex values are compressed-video estimates; no 2023 opening was held, so when captions began is inferred. Every build recipe in the chapter is an outside rebuild. For vertical shorts the adaptation rules are in [doac-shorts-9x16](../doac-shorts-9x16/SKILL.md).
