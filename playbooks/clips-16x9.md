---
title: "Playbook: the 16:9 Clips-channel clip, start to finish"
summary: "Cut one topic from a finished episode into a 4:07-5:20 clip: open on the host's question, about 3 cuts per minute, no graphics, hard cut to a 9.5 s end card, speech-only audio at -17 to -19 LUFS, and a verified deep link."
status: "working draft, unofficial independent study"
evidence tier mix: "A for length, opening, no-graphics, cut rate, end-card length and audio (two measured clips, 2022-23). B for passage joining, end-card layout, title and description pattern, and the back-catalogue fact. Topic choice is a craft default (C)."
---

# Playbook: the 16:9 Clips-channel clip, start to finish

> Unofficial independent study of the Diary of a CEO (DOAC) editing style. Only two Clips files were measured, both from 2022-23, so treat every figure as a description of that sample.

**What you will make.** One 16:9 clip of 4:07-5:20 (measured 320.0 s and 246.6 s) taken from the body of a finished episode. It is a different product from the trailer: the trailer rules do not apply (R-CLP-01 [A]). Detail: [13 Clips and shorts](../docs/13-clips-and-shorts.md), Part A. The recipe is [Story Recipe 7](recipes.md).

## Product comparison (so you pick the right playbook)

| | trailer | **clip** | interview-excerpt short | tips short |
|---|---|---|---|---|
| length | 99.6-135.4 s | **4:07-5:20** | 92 s | 67 s |
| cuts per minute | about 32-53 | **3** | 29+ | 1.8 |
| captions | 60-95% of seconds | **none** | 5 treatments | yellow, outlined |
| brand | none in trailer | **9.5 s end card** | 4.35 s overlay | persistent bug |
| opens on | guest in the chair | **host question** | mid-claim guest with title box | title box |
| ends on | open loop, then black | **hard cut to end card** | host question plus overlay | mid-clause |

If the brief says "short", go to [shorts-9x16](shorts-9x16.md). If it asks for a fresh promo of the episode, stop: that is a trailer ([trailer-16x9](trailer-16x9.md)). The insider rejected both a single "most interesting part" clip and a stitch of three or four clips as a promo because they skip the journey (R-CLP-20 [B]).

## Inputs

- The finished long-form episode and its chapter list; the full-episode URL.
- The host's end-card artwork (portrait plus stack lettering).
- A Clips team is separate in the source's account (R-CLP-19 [B]); decide who owns the clip before you start.

## Steps

1. **Choose ONE topic from the body.** How DOAC chooses is not documented. Craft default [C]: pick one question and its complete answer arc, with a beginning a stranger can follow. Length follows the story, not a template (R-CLP-02).
2. **No trailer, no bumper, no sponsor read, no black card** inside the clip [A] (R-CLP-02).
3. **Open on the host's question**, not the guest's strongest line (host on screen 0-7.5 s in one clip, 1.7-52.4 s in the other). The hook is the title and thumbnail [A] (R-CLP-03). Package it with [thumbnails](thumbnails.md).
4. **Put zero graphics in the clip:** no captions, lower thirds, name cards, logo bug, progress bar or B-roll [A] (R-CLP-04). (Hence swear-word asterisks are not a clip issue: there are no captions.)
5. **Cut about 3 cuts per minute** (3.0 and 2.9), median shot 15.5 and 8.3 s, longest 40.6 and 66.2 s. Follow the speaker. Use the wide only to punctuate a question-and-answer exchange. Reactions are rare: the host is on screen 11-21% of the time, mostly speaking [A] (R-CLP-05). Do not apply the trailer cut rate.
6. **If you join separate passages** (one measured clip is 8 passages of 40-52 s), join on an angle change so the jump is masked, and keep chapter markers within 1.0 s of the cuts [B] (R-CLP-06). The masking mechanism is our inference [C]. Keep a viewer's context: the answer must still make sense with the middle removed; never change what the guest meant (R-QA-09).
7. **End with a hard cut** from the guest's phrase to a 9.5 s end card (9.48 s and 9.56 s measured). No host sign-off; the last 0.3 s is digital silence [A] (R-CLP-07).
8. **Build the end card** [B] (R-CLP-08): low-key centred portrait of the host; the stack "THE DIARY OF A / CEO / WITH STEVEN BARTLETT"; a white tilted "CLIPS" sticker at the lower right of "CEO"; two caps labels, "WATCH LAST EPISODE" (2022) or "WATCH THE FULL EPISODE" (2023) at left and "SUBSCRIBE" at right where YouTube end-screen widgets go; a slow push-in of about 8% over 6 s. The label changed between the two years: check your era. Component: [`../components/end-card/`](../components/end-card/) (set `"variant": "clips"` in its props; `sample.props.json` is the Clips card). Use your own portrait and lettering; never use another show's.
9. **Master the audio** as raw interview audio with no bed: a speech-only master of -17 to -19 LUFS (measured -17.2 and -18.6, peaks -0.3 and -1.0) and an end card 4-5 dB louder (-14.0 LUFS measured) [A] (R-SND-41, R-CLP-09). Whether the end card is music is inferred [C]. Do not run the trailer chain.
10. **Write the title and description** [B] (R-CLP-10): the title is a sentence in Title Case with no "!" and the guest name possibly last ("Why <Guest>'s Lowest Moment Was Winning The Title"; "This Is How <Name> Became A Winner: <Guest>"); description line 1 is "Watch the full episode here -" plus the episode URL with a `&t=` deep link. **Click the deep link and check it lands on the clip's story**: one measured link landed in the wrong chapter (unexplained).
11. **Release as back catalogue.** The two measured clips were published 32 and 363 days after their episodes and reached 0.42% and 0.97% of the episode's views (R-CLP-11 [B]). Do not expect a trailer's reach.

## QA checklist

- [ ] Opens on the host's question; no graphics of any kind (R-CLP-03, R-CLP-04).
- [ ] About 3 cuts per minute; hard cut to the 9.5 s end card; no host sign-off (R-CLP-05, R-CLP-07).
- [ ] Speech-only audio between -17 and -19 LUFS; end card 4-5 dB louder (R-SND-41).
- [ ] Deep link in description line 1 lands on the clip's story (R-CLP-10).
- [ ] Meaning of every joined passage checked against the full answer (R-QA-09).
- [ ] No trailer rule leaked in: no captions, no flashes, no sub-bass hit, no black card.

Measure it: `python3 tools/measure.py <workdir> clip.mp4 0.06` gives cut counts, shot lengths, black and loudness. There is no clip-specific `qa/doac_qa.py` mode; do not run `--mode current` on a clip (it is calibrated on trailers), use the numbers above (see [16](../docs/16-qa-checklist.md): no equivalent script for the body, clips or shorts).

## Common mistakes

- Adding captions, a logo bug or B-roll to a clip (R-CLP-04).
- Opening on the guest's best line instead of the host's question (R-CLP-03).
- Using the 2022 end-card label on a later clip without checking the era (R-CLP-08).
- Trusting the deep link without clicking it (R-CLP-10).
- Averaging a clip with a short, or a clip with a trailer, into one template (R-CLP-01).

## Evidence limits

Two clips, both 2022-23, with different hosts-on-screen patterns. No retention or performance data. End-card music, selection method and the team that cuts Clips are unknown or inferred.
