---
name: doac-clips-16x9
description: "Cut a 16:9 Clips-channel clip from a finished DOAC-style episode. Use when the user says: cut a clip from the episode, YouTube clip, Clips channel, 5 minute clip, pull a topic out of the episode, clip end card, clip title and description, deep link, watch the full episode link. Opens on the host's question, about 3 cuts per minute, no graphics, hard cut to a 9.5 s end card, speech-only audio at -17 to -19 LUFS."
title: "Skill: doac-clips-16x9 (the 4:07-5:20 Clips-channel clip)"
summary: "Cut one topic from the body of a finished episode into a 4:07-5:20 clip: open on the host's question, about 3 cuts per minute, no graphics of any kind, hard cut to a 9.5 s end card, raw interview audio at -17 to -19 LUFS, a Title Case title with no exclamation mark and a verified deep link."
status: "working draft, unofficial independent study"
evidence tier mix: "A for length, opening, no-graphics, cut rate, end-card length and audio (two measured clips, 2022-23). B for passage joining, end-card layout, title and description pattern and the back-catalogue fact. Topic choice is a craft default (C)."
---

# doac-clips-16x9

Unofficial independent study. Only two Clips files were measured, both from 2022-23: every figure describes that sample. Distils chapter [13 Clips and shorts](../../docs/13-clips-and-shorts.md) Part A and [clips-16x9](../../playbooks/clips-16x9.md); recipe [Story Recipe 7](../../playbooks/recipes.md). A clip is a different product from the trailer and the trailer rules do not apply (R-CLP-01 [A]). Vertical clips are [doac-shorts-9x16](../doac-shorts-9x16/SKILL.md).

## Choose the right product

| | trailer | clip | interview-excerpt short | tips short |
|---|---|---|---|---|
| length | 99.6-135.4 s | 4:07-5:20 | 92 s | 67 s |
| cuts per minute | about 32-53 | 3 | 29+ | 1.8 |
| captions | 60-95% of seconds | none | 5 treatments | yellow, outlined |
| opens on | guest in the chair | host question | mid-claim guest with title box | title box |
| ends on | open loop, then black | hard cut to end card | host question plus overlay | mid-clause |

A fresh promo of the episode is a trailer, not a clip. A single "most interesting part" clip or a stitch of three or four clips fails as a promo because it skips the journey (R-CLP-20 [B]).

## Inputs

The finished long-form episode, its chapter list and URL, the host's end-card artwork (your own portrait and lettering), a decision on who owns the clip (the Clips team is separate in the source's account, R-CLP-19 [B]).

## Steps

1. **Choose ONE topic from the body.** How DOAC chooses is not documented. Craft default [C]: one question and its complete answer arc, with a beginning a stranger can follow. Length follows the story (R-CLP-02).
2. **No trailer, bumper, sponsor read or black card inside the clip** [A] (R-CLP-02).
3. **Open on the host's question**, not the guest's strongest line [A] (R-CLP-03). The hook is the title and thumbnail ([doac-packaging](../doac-packaging/SKILL.md)).
4. **Zero graphics [A]** (R-CLP-04): no captions, lower thirds, name cards, logo bug, progress bar or B-roll. Therefore swear-word asterisks are not a clip issue.
5. **Cut about 3 cuts per minute** (3.0 and 2.9), median shot 15.5 and 8.3 s, longest 40.6 and 66.2 s. Follow the speaker; the wide only punctuates a question and answer. The host is on screen 11-21% of the time, mostly speaking [A] (R-CLP-05). Do not apply the trailer cut rate ([doac-cutting-and-zooms](../doac-cutting-and-zooms/SKILL.md)).
6. **If you join passages** (one measured clip is 8 passages of 40-52 s), join on an angle change so the jump is masked and keep chapter markers within 1.0 s of the cuts [B] (R-CLP-06; the masking mechanism is our inference, C). The answer must make sense with the middle removed; never change what the guest meant (R-QA-09).
7. **End with a hard cut** from the guest's phrase to a 9.5 s end card (9.48 and 9.56 s measured). No host sign-off; the last 0.3 s is digital silence [A] (R-CLP-07).
8. **Build the end card [B]** (R-CLP-08): low-key centred portrait of the host; the stack "YOUR / SHOW / WITH HOST NAME" in your own lettering; a white tilted "CLIPS" sticker at the lower right of the big word; two caps labels where end-screen widgets sit ("WATCH LAST EPISODE" in 2022, "WATCH THE FULL EPISODE" in 2023 at left; "SUBSCRIBE" at right); a slow push-in of about 8% over 6 s. Check your era. Component [`../../components/end-card/`](../../components/end-card/) with `"variant": "clips"` (`sample.props.json`).
9. **Master the audio** as raw interview audio with no bed: speech-only -17 to -19 LUFS (measured -17.2 and -18.6, peaks -0.3 and -1.0), end card 4-5 dB louder (about -14.0 LUFS) [A] (R-SND-41, R-CLP-09). End-card music is inferred [C]. Do not run the trailer chain; see [doac-sound-design](../doac-sound-design/SKILL.md).
10. **Write the title and description [B]** (R-CLP-10): a sentence in Title Case, no "!", guest name possibly last; description line 1 is "Watch the full episode here -" plus the episode URL with a `&t=` deep link. **Click the deep link and confirm it lands on the clip's story**; one measured link landed in the wrong chapter.
11. **Release as back catalogue.** The two clips published 32 and 363 days after their episodes and reached 0.42% and 0.97% of the episode's views (R-CLP-11 [B]). Do not expect a trailer's reach.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir clip.mp4 0.06            # cuts, black, silence, loudness (doac_qa.py is for trailers only)
python3 "$DOAC_PLAYBOOK/process/validate.py" project/
```

## Outputs

A 16:9 clip file with the end card baked in, a title, a description with a verified deep link, a note of the passages joined and their cover.

## QA gates

Opens on the host's question; no graphics of any kind; about 3 cuts per minute; hard cut to the 9.5 s end card; no host sign-off; speech-only audio -17 to -19 LUFS; deep link checked; meaning of every joined passage checked against the full answer; no trailer rule leaked in (no captions, flashes, sub-bass hit or black card). There is no clip mode in `qa/doac_qa.py` (calibrated on trailers, do not use `--mode current`); measure with `python3 tools/measure.py <workdir> clip.mp4 0.06` for cut counts, shot lengths, black and loudness. Delivery steps: [doac-export-delivery](../doac-export-delivery/SKILL.md).

## Common mistakes

- Adding captions, a logo bug or B-roll (R-CLP-04).
- Opening on the guest's best line (R-CLP-03).
- Using the 2022 end-card label on a later clip without checking the era (R-CLP-08).
- Trusting the deep link without clicking it (R-CLP-10).
- Averaging a clip with a short or a trailer into one template (R-CLP-01).

## Evidence limits

Two clips, both 2022-23, with different host-on-screen patterns. No retention or performance data. End-card music, selection method and the team that cuts Clips are unknown or inferred.
