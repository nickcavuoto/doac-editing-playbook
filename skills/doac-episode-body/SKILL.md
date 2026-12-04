---
name: doac-episode-body
description: "Cut the full 16:9 episode of a DOAC-style podcast behind the trailer. Use when the user says: edit the full episode, cut the interview, long form, episode body, chapters, sponsor read, ad break, archive photo cards, end card, host intro after the trailer, how many cuts per minute for the episode, build the opening block. Covers the opening block, about 3.2 cuts per minute with nothing on screen, host-led chapters, photo cards, sponsor read machinery, close and 9.3 s end card."
title: "Skill: doac-episode-body (opening block, body, chapters, photo cards, reads, close)"
summary: "Cut the 80-126 min episode: lay the opening block after the trailer, cut the body at about 3.2 cuts per minute following the speaker with nothing on screen, start each chapter on the host asking, add archive photo cards, build host-read sponsor breaks, close with the notebook shot and the 9.3 s end card."
status: "working draft, unofficial independent study"
evidence tier mix: "Mostly B: the body rules come from one measured episode (360p, no transcript, never listened to). Two Clips files agree on cut rate (A). Delivery numbers are A/B. Sponsor-read machinery is a reconstruction. Craft defaults are marked C."
---

# doac-episode-body

Unofficial independent study. Distils chapter [12 Full episode](../../docs/12-full-episode.md) and [episode-16x9](../../playbooks/episode-16x9.md). The body grammar differs from the trailer: do not carry trailer captions, effects, graphics or cut rate into it (R-FMT-10, R-EPI-10). Agent roles: cut-planner (`cut-plan.json`), graphics-designer for cards. Cut grammar: [doac-cutting-and-zooms](../doac-cutting-and-zooms/SKILL.md). Packaging after the cut: [doac-packaging](../doac-packaging/SKILL.md). Delivery: [doac-export-delivery](../doac-export-delivery/SKILL.md).

## Inputs

A locked trailer ([doac-trailer-16x9](../doac-trailer-16x9/SKILL.md)); every camera angle including host listening (R-ING-04); a host pick-up to camera and one per sponsor read [C] (R-ING-09); archive photos and documents (R-ING-08 [C]); sponsor logos and URLs (R-EPI-13); end-card artwork.

## Steps

1. **Pick the era look first [A]** (R-FMT-02): 2022 is a 7.3 s bumper, 57-60 s trailer, finished ending, host "So without further ado", title card; 2024-25 is trailer, black, host message (11-44 s (11-27 s in four of five, R-TRL-59; the 44 s message is the one episode measured end to end, R-EPI-01 [B])), interview; 2026 is trailer, black about 5 s, brand ident card, host question with an audio-track card. No era stated: 2025-26.
2. **Lay the opening block [B]** (R-EPI-01): measured example, black 4.12 s, host solo message 44 s, wide two-shot 3.6 s, host's opening question as one uninterrupted 41 s shot, first guest shot at 205 s. Fade the host up from black over about 1 s (R-GFX-36); three angles in about 6 shots; no overlay; no pause of 1 s or more. Grade the message darker and warmer and master it about 3 LU hotter, about -13.7 LUFS (R-EPI-02, R-LOOK-03). Do not pay off the trailer's cliffhanger here (R-EPI-18). A dubbing notice, Community Notes banner and roadmap bar are one-offs (R-EPI-03, R-EPI-04, R-GFX-51); 2026 card: [`../../components/brand-ident-card/`](../../components/brand-ident-card/).
3. **Cut the body [B]** (R-EPI-06 to R-EPI-09, R-CUT-32 to R-CUT-34): about 3.2 cuts per minute (mean 3.18; median shot about 10.7 s; hour one 3.73, hour two 2.66); no ramp toward the end; the Clips pair agrees (3.0 and 2.9) [A]. Follow the speaker: guest about 83%, host about 16%, photos 1-2%; 3/4 medium is home, tight for emotional beats. Cut less where the guest pauses more (the emotional chapter ran 1.4 cuts per minute). Keep the pauses (about 509 spans of 1 s or more, about 11% of time, median 1.4 s) (R-ING-10, R-CUT-34). Wide two-shot as punctuation, median 5.4 s (R-EPI-09).
4. **Put nothing on screen in the interview [A]** (R-EPI-10): no lower thirds, name straps, chapter cards, corner bug, burned captions, quote or stat cards. The guest's name never appears in the body.
5. **Grade the body once** (R-EPI-17, R-LOOK-02): full-frame 16:9, no letterbox, one manual grade per episode ([doac-colour-look](../doac-colour-look/SKILL.md)).
6. **Start every chapter on the host asking [B]** (R-EPI-05): 19 of 19 chapters. Cut from the guest to the host as the next question begins; no chapter card, no change in grade or tempo. Set the chapter stamp to the whole second of that cut.
7. **Archive photo cards, the only body B-roll [B]** (R-EPI-11, R-BRL-24): at least 19, 3.5-17 s each (median about 6.5 s), 18 before 1:10. Hard cut to a black full frame holding a rounded-corner card (height 98-99% of frame, width about 55% for squares), thin light-leak strip on square cards, film grain, slow drift, optional small caption; return with a hard cut or short dissolve. No stock, film clips or screen graphics apart from the read.
8. **Sponsor reads, if booked [B]** (R-EPI-12 to R-EPI-14): host-read breaks inside a chapter (measured at 54.7% and 74.7% of runtime, 2.2% in all). Machinery: black bookend 0.56-1.16 s then a 1 s fade up; white progress bar flush to the bottom edge (2.8% of frame height) growing linearly over the whole read; logo sting of 3-5 s mid-read; end call-to-action over the last 6-15 s with the URL typed letter by letter and an animated cursor click; optional product recording; host on three reused angles, no pause of 1 s or more; master about 3 LU hotter (-13.4 against -16.2 to -16.8); no "Sponsored" label in the measured episode (one file, not a rule: **Craft default (C)** says local advertising-disclosure law and platform rules override it, and every sponsor is disclosed wherever either requires it). Component: [`../../components/sponsor-progress-bar/`](../../components/sponsor-progress-bar/). A different, dimmer set is allowed (R-ING-09).
9. **Close and build the end card [B]** (R-EPI-15, R-EPI-16): last guest shot to a 24.3 s shot of hands writing in a notebook, fading in from dark; a continuous bed starts at that cut after about 2 s of near silence (-70 to -80 dB), fades to about -52 dB, fade to black, hard cut to the end card; no host sign-off. End card 9.3 s, static, black with faint texture, subscribe arrow, an empty circle and two empty 16:9 slots for end-screen elements. Component: [`../../components/end-card/`](../../components/end-card/) (episode variant).
10. **Audio floor and loudness [B]** (R-EPI-19, R-SND-42): body dry, no bed, voices near a digital floor between phrases (5th percentile -81 to -83 dBFS); whole episode about -16.5 LUFS, LRA 9.4; aim for -16 to -17 LUFS, true peak at or below -1 dBTP (R-DEL-02); closing shot and end card about -20.7 LUFS.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir episode.mp4 0.06    # cut counts, black, loudness (doac_qa.py is for trailers only)
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
```

## Outputs

`cut-plan.json` for the episode, the chapter list, the sponsor-read plan, `overlays.json` entries for photo cards and reads, a master with the end card baked in.

## QA gates

No script covers the body; do not run `qa/doac_qa.py` on it. Use `python3 tools/measure.py <workdir> episode.mp4 0.06` for cut counts, black and loudness, and the body block of [16 QA checklist](../../docs/16-qa-checklist.md): about 3.2 cuts per minute; nothing on screen apart from photo cards, read machinery and one-off notices; every chapter starts on the host asking; trailer not paid off at the top; reads have bookend, bar, sting, typed URL and a hotter master; closing shot then the 9.3 s end card.

## Common mistakes

- A lower third, name strap or chapter card (R-EPI-05, R-EPI-10).
- Removing silences, or using the pod cut as the long form (R-ING-07, R-ING-10).
- Paying off the trailer's cliffhanger at the head of the episode (R-EPI-18).
- Treating the roadmap bar, banner or product recording as standard (R-EPI-03, R-EPI-04, R-EPI-13).
- Labelling a read "Sponsored" from one episode's evidence (R-EPI-12, R-PKG-26), or dropping a required sponsor disclosure because the measured episode had none (Craft default: law and platform rules come first).

## Evidence limits

One episode measured (126 min, 360p), so most body figures are B. Whether the host message, banner and roadmap recur is unknown; the sponsor-read steps are a reconstruction. Nothing describes the long-form team; give it its own writer and pass order [C].
