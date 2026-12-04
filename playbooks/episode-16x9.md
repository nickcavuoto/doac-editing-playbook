---
title: "Playbook: the full 16:9 episode edit, start to finish"
summary: "Cut the long conversation (about 80-126 min) behind a trailer: the opening block, a body at about 3 cuts per minute with nothing on screen, host-led chapters, archive photo cards, sponsor reads, the close, the end card, then packaging and delivery."
status: "working draft, unofficial independent study"
evidence tier mix: "Mostly B: the body rules come from one measured episode (360p, no transcript, never listened to). Two Clips files agree on cut rate (A). Delivery numbers are A/B. Craft defaults are marked C."
---

# Playbook: the full 16:9 episode edit, start to finish

> Unofficial. Independent study of the Diary of a CEO (DOAC) editing style; not endorsed by DOAC. Body figures describe one measured episode and are tier B. No source describes the long-form team or its turnaround; the steps below are the measured picture turned into a procedure.

**What you will make.** One 16:9 episode file of 79.5-126.3 min in the measured sample: trailer, black, host message or brand ident, the interview, host-read sponsor breaks if booked, a closing shot and a 9.3 s end card, with chapters, dubs if they exist and a release package. Detail: [12](../docs/12-full-episode.md), [13](../docs/13-clips-and-shorts.md) (for clips cut from it), [14](../docs/14-thumbnails-titles-packaging.md), [15](../docs/15-export-delivery.md).

The episode body is a different grammar from the trailer. Do not carry trailer captions, effects, graphics or cut rate into it (R-FMT-10, R-EPI-10).

## Inputs

| item | note |
|---|---|
| locked trailer ending on black and boom | built with [trailer-16x9](trailer-16x9.md) |
| every camera angle including the host's listening angle | R-ING-04 |
| pick-up of the host talking to camera, plus one per sponsor read | craft default [C] (R-ING-09): the solo message is graded darker, the read may sit in a different set |
| archive photos and documents from the research brief and the guest | R-ING-08 [C] |
| sponsor logos, call-to-action URLs, optional product screen recording | R-EPI-13 |
| chapter list (written after the cut) and end-card artwork | R-PKG-22 |

## Step 1. Pick the era look before laying anything down [A] (R-FMT-02)

| era | opening block |
|---|---|
| 2022 | 7.3 s bumper, 57-60 s trailer, finished ending, host "So without further ado", title card with subscribe click |
| 2024-25 | no bumper; trailer, black, host message (11-44 s (11-27 s in four of five, R-TRL-59; the 44 s message is the one episode measured end to end, R-EPI-01 [B])), interview |
| 2026 | trailer, black about 5 s, brand ident card, host question with audio-track card |

Everything below is measured on the 2025 pattern. No era stated: use 2025-26.

## Step 2. Lay the opening block [B] (R-EPI-01)

McConaughey times, seconds from file start: trailer picture ends 112.2, black 4.12 s (to 116.3), host solo message 116.4-160.5 (44 s), wide two-shot 160.5-164.1 (3.6 s), host's opening question as one uninterrupted 41 s shot 164.1-205.0, first guest shot 205.0. First interview material arrives 83-205 s from the start across the eight files.

1. Fade the host up from black over about 1 s (R-GFX-36). Use three angles in about 6 shots; no overlay; no pause of 1 s or more.
2. Grade the message darker and warmer than the interview host (mean luma 48-51 against 67-69; mean RGB about (57, 50, 45) against (81, 66, 61)); master it about 3 LU hotter, about -13.7 LUFS (R-EPI-02, R-LOOK-03).
3. Cut the wide, then the first question as one shot. Do not pay off the trailer's cliffhanger here; the interview runs in its own order from its own first question (R-EPI-18).
4. Only if the episode has dubs: a notice over the first question. McConaughey used a Community Notes banner at 163.4-184.0 s; the 2026 episode used a player-settings card "Watch in Original Audio" about 129-142 s for an interpreted interview. One-offs tied to dubbing (R-EPI-03, R-GFX-51). The chapter roadmap bar (186.4-198.9 s, four parts, five large dots) is optional and appeared once (R-EPI-04). Component: [`../components/brand-ident-card/`](../components/brand-ident-card/) for the 2026 card.

## Step 3. Cut the body [B] (R-EPI-06 to R-EPI-09, R-CUT-32 to R-CUT-34)

1. Cut at about 3.2 cuts per minute (mean 3.18; mean shot 18 s, median about 10.7 s; hour one 3.73, hour two 2.66). Do not ramp toward the end. The Clips pair agrees (3.0 and 2.9) [A] (R-EPI-06).
2. Follow the speaker: guest on screen about 83%, host about 16%, photos 1-2%. The 3/4 medium with the mug is the home shot; tight for emotional or emphatic beats; profile or low wide when he stands (R-EPI-08, R-CUT-33).
3. Cut less where the guest pauses more: the cut rate correlated -0.69 with long-silence rate; the emotional chapter ran 1.4 cuts per minute with 8.3 pauses of 1 s or more per minute (R-EPI-07).
4. Keep the pauses: about 509 spans of 1 s or more, about 11% of interview time, median 1.4 s (R-ING-10, R-CUT-34). Do not run a remove-all-silences pass.
5. Use the wide two-shot as punctuation: 15 in the episode, median 5.4 s, about one every 8 minutes; over-the-shoulder and reverse runs of about 30 s for reflection (R-EPI-09).
6. Put nothing on screen in the interview: no lower thirds, name straps, chapter cards, corner bug, burned captions, quote or stat cards. The guest's name never appears in the body (R-EPI-10 [A]).
7. Grade the body once: full-frame 16:9, no letterbox, one low-key warm grade for the whole show (mean luma 67-86, 1st percentile 0, 99th 176-194, red minus blue +12 to +23). Grade per episode, no shared LUT (R-EPI-17, R-LOOK-02). Measured on a 360p copy: it fixes level and cast, not a LUT. Manual process: [colour-grading](colour-grading.md).

## Step 4. Chapters start on the host asking [B] (R-EPI-05)

Cut from the guest to the host as the host's next question begins. 19 of 19 interview chapters did this. No chapter card, title or marker on screen; change nothing in grade, framing or tempo. Set the YouTube chapter stamp to the whole second of that cut (the cut fell 0-0.96 s after the stamp in 15 of 19). Chapter naming is in [thumbnails](thumbnails.md).

## Step 5. Archive photo cards, the only body B-roll [B] (R-EPI-11, R-BRL-24)

At least 19 in the episode, 3.5-17 s each (median about 6.5 s), 18 of them before 1:10. Build each as: hard cut to a black full frame holding a rounded-corner card (height 98-99% of frame, width about 55% for square photos), a thin yellow-green light-leak strip on the left edge of square cards, film grain, slow drift; optional bottom-left caption at 3.5% of frame height. Return to the interview with a hard cut or a short dissolve. A handwritten card can run full for 17 s and again for 11 s while the host reads it. The film-clip burst (five clips of about 1.3 s) is a one-off. No stock, no film clips, no screen graphics apart from the sponsor read.

## Step 6. Sponsor reads, if booked [B] (R-EPI-12 to R-EPI-14)

1. Place each as a host-read break inside a chapter. McConaughey: break 1 at 1:09:03 (54.7% of runtime) after 65 min 38 s of interview; break 2 at 1:34:17 (74.7%). Total 167.1 s (2.2% of runtime) plus 4.6 s of black. No "Sponsored" label and no chapter marker for them in that episode. Other episodes differ: two have "Ads" chapters, three have none (R-PKG-26). **Craft default (C), not a measurement: disclosure.** The measured episode carried no on-screen label, but that records one file, not the law. Local advertising-disclosure law and platform rules override this and the rest of this section: where either requires it, disclose every sponsor (a spoken or on-screen "Sponsored" or "Paid partnership" line and the platform's paid-promotion switch), whatever the measured episode did.
2. Machinery for each read (a reconstruction, not DOAC's stated method): (a) black bookend 0.56-1.16 s then a 1 s fade up on the host; (b) white progress bar flush to the bottom edge, 2.8% of frame height, growing linearly from 0 to 100% over the whole read; (c) logo sting of 3-5 s mid-read in a corner; (d) over the last 6-15 s an end call-to-action drawn as a UI field with the URL typed letter by letter and a button with an animated cursor click; (e) optional full-screen product recording (12.7 s once); (f) host on three reused angles, no pause of 1 s or more; (g) master about 3 LU above the interview (-13.4 LUFS against -16.2 to -16.8); (h) black bookend and a hard cut to the host in the normal set. Component: [`../components/sponsor-progress-bar/`](../components/sponsor-progress-bar/).
3. A different, dimmer set for a read is allowed (mean luma 60); the other reads reused the interview set (R-ING-09).

## Step 7. Close the episode and build the end card [B] (R-EPI-15, R-EPI-16)

1. Cut the last guest shot to a 24.3 s shot of hands writing in a notebook, fading in from dark. Start a continuous bed at that cut after about 2 s of near silence (-70 to -80 dB): -21.4 dB at 7552 s, -18.7 at 7560, -14.9 at 7565, then down to -52 at 7574 (R-SND-43). Fade to black, then hard cut to the end card. No host sign-off is in the file. "Music" is inferred from levels [C].
2. End card, 9.3 s, static: black ground with faint topographic texture; "subscribe" with a hand-drawn arrow; white DOAC block logo; an empty circle for the avatar; two empty 16:9 rectangles under "you'll love these!"; a camera-brand credit. Leave the circle and rectangles empty for end-screen elements [C]. Closing shot and card about 4 LU below the interview, near -20.7 LUFS. Component: [`../components/end-card/`](../components/end-card/).

## Step 8. Audio floor and loudness [B] (R-EPI-19, R-SND-42)

Keep the body dry: no bed, no room tone; voices sit near digital silence between phrases (5th percentile -81 to -83 dBFS). Whole episode about -16.5 LUFS, LRA 9.4, true peak about -3 dBTP measured; aim for -16 to -17 LUFS with a true-peak ceiling at or below -1 dBTP (R-DEL-02). Host message and reads about 3 LU hotter; trailer about 1 LU hotter than the interview (R-SND-40, one episode).

## Step 9. Package and deliver

1. Thumbnail, title, description with chapters, tags, release slot: [thumbnails](thumbnails.md).
2. Deliver one 16:9 file with the end card baked in; sequence frame rate equals the source rate; no subtitle file (rely on auto captions); dubbed tracks attached with the notice in the first question (R-DEL-01, R-DEL-03, R-DEL-04). UK-origin episodes measured 25 fps; an interpreted one 24 fps.
3. Private-link upload to see whether YouTube flags monetisation; swear words asterisked in captions of any trailer or short (R-DEL-06, R-CAP-41).
4. Publish Monday or Thursday about 08:00 UK time (R-PKG-28) [A].

## QA

No script covers the body. Run `python3 qa/doac_qa.py` only on the trailer (it measures the trailer window). Use the episode body and breaks block of the [16 QA checklist](../docs/16-qa-checklist.md): about 3.2 cuts per minute, nothing on screen apart from photo cards, read machinery and one-off notices, every chapter starts on the host asking, trailer not paid off at the top, reads have bookend, bar, sting, typed URL and a hotter master, closing shot then the 9.3 s end card.

## Common mistakes

- Putting a lower third, name strap or chapter card on the guest (R-EPI-05, R-EPI-10).
- Removing silences or using the de-fluffed pod cut as the long-form (R-ING-07, R-ING-10).
- Paying off the trailer's cliffhanger at the head of the episode (R-EPI-18).
- Treating the roadmap bar, Community Notes banner or a product-demo screen recording as parts of every episode (R-EPI-03, R-EPI-04, R-EPI-13).
- Labelling a read "Sponsored" or adding an ad chapter from one episode's evidence (R-EPI-12, R-PKG-26), or, the other way round, dropping a required disclosure because the measured episode had none: local law and platform rules come first (Craft default).
- Reading a time off a contact-sheet tile without its offset: on the 30 s full-episode sheets a tile was its label plus 15 s.

## Evidence limits

One episode measured (the 126 min, 360p copy with no transcript), so most body figures are B. Whether the host message, banner and roadmap bar recur is unknown. The sponsor-read steps are a reconstruction. Long-form team structure and turnaround are not described anywhere; give the long form its own owner and pass order (craft default [C]).
