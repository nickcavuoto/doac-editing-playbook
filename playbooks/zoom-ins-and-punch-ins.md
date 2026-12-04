---
title: "Playbook: zoom-ins, punch-ins and the other scale and focus moves"
summary: "When and how to punch in on one word (0.5-0.7 s), use a 1.0-1.3x crop as an angle change, pull focus, blur through a cut, push slowly on a still, fake a second camera, and use the insider's crash zoom and Dutch angle for single moments; and what the insider's word 'zoom-in' actually means (a review pass, not a camera move)."
status: "working draft, unofficial independent study"
evidence tier mix: "Punch-in length, crop-as-angle, focus pull and blur-through are A or B (measured). Crash zoom, Dutch angle and virtual pan are insider-only (B, no values). Scale values come from outside rebuilds (C) and are not DOAC's."
---

# Playbook: zoom-ins, punch-ins and the other scale and focus moves

> Unofficial independent study. DOAC's scale values are unknown. Where this page gives a number for a scale or a blur it is an outside editor's setting (tier C) and is labelled as such.

## First, what "zoom-in" means (read this before you search the rules)

In the insider's vocabulary, a **zoom-in is one focused review pass of one layer** (the music, the sound design, the B-roll, the text), not a camera move [B] (R-ROL-03, R-TRL-67). The sequence is: dialogue foundation, then a zoom-in on music with dialogue off, a zoom-in on sound design with no music and no dialogue, a zoom-in on B-roll with sound off, a zoom-in on text, then the ratios. That sense is covered in [production-process](production-process.md) and [editing-process](editing-process.md).

This playbook covers the other sense: moves that change scale or focus inside the picture. They are all small, short and used for single moments.

## The moves, with measured numbers

| move | what to make | numbers | tier and rule |
|---|---|---|---|
| **punch-in on one emphatic word** | crop tight on the face for one word; cut on a beat; never hold | 0.5-0.7 s; measured 0.68 s (outlined, glowing QUITTING in a strip band at 84.08-84.76 s in one trailer) | A (R-CUT-22) |
| **crop as an angle change** | a digital scale change inside one take counts as an angle and is acceptable cover for a cut | 1.0-1.3x between adjacent shots | B (R-CUT-23) |
| **re-angled thought** | change framing every 1.1-2.5 s inside one 15-50 s thought | holds of 1.1-3.8 s, never past about 4 s | A (R-CUT-07) |
| **blur-through cut** | soften the outgoing picture, re-sharpen on the new take | outgoing blur 2-4 frames; re-sharpen within about 4 frames | A (R-CUT-25) |
| **focus-pull reveal** | start defocused (or from black) and pull sharp | about 1.6 s; one measured at 14.7-16.3 s with a fade up from black | A (R-CUT-25, R-LOOK-13) |
| **slow push on a still** | every still gets a frame, a vignette and a slow push of a few percent, and blurs in | "a few percent" (an analyst's note, not a measured percentage) | A (R-BRL-09) |
| **whip, zoom or smear transition** | between a close-up and a card or B-roll | 0.4-1 s | A (R-GFX-37) |
| **letterbox close** | bars close over 1.3 s (not a zoom, but a scale of the frame) for an actor's hook only | 8.33% of height each; opens over 23.48-26.2 s and never returns | B (R-GFX-28; [letterbox-bars](../components/letterbox-bars/)) |
| **pulsing shrunk window** | a window of about 81% x 64% pulses on the beat | about once per second, one clip (2022) | B (R-GFX-31) |
| **crash zoom on the host's eye** | repeated zoom for a hit with a VFX payoff | no values; insider says it was done by hand over hours | B, single witness (R-CUT-24) |
| **Dutch angle plus focus pull** | a small zoom with slight rotation, plus a small focus pull "as if the camera person wasn't ready", when the genre flips on a word | no degrees, no duration | B, single witness (R-CUT-24, R-LOOK-15) |
| **virtual pan** | a pan on a locked shot timed to the music, as the one small fault | no travel or duration | A existence, B principle (R-LOOK-13, R-CUT-26) |
| **zoom blur** | leap into another world; pull the eye to one thing | not resolved on frames | B, unconfirmed (R-GFX-38) |

Use one deliberate imperfection per hook or sequence so a shot feels raw; edits should not be noticed (R-LOOK-13, R-QA-06).

## Procedure: a punch-in on one word

1. Pick the one word the guest hits (an emphatic or swear word, a number, the payoff), the one the caption already stresses. How often: measured, one punch-in in the eight openings and none in the body, so the real rate is unknown; craft default [C], not DOAC evidence: 0-3 per 100 s trailer, at least 20 s apart, none if no word earns it, never on the final listening hold, inside a held vulnerable answer or in the slow last 30 s. The full when, how long, how far and how often answers are in the [punch-in decision table](../docs/06-cutting-grammar.md) in chapter 06 ("Punch-in decision table").
2. Mark the word's start and end on the transcript. The punch-in is 0.5-0.7 s (about 12-18 frames at 25 fps) and starts on the word's onset.
3. Make a tight crop of the guest's face on a higher video track, or on an adjustment layer over only that word. The scale peak is yours to choose; DOAC's is unknown (craft default [C]: about 115-125% of the previous shot's scale, because a bigger move starts to read as a crash zoom, R-CUT-24). Outside starting points (tier C, not DOAC): a one-key Transform Scale move reading 100.1 with Bezier ease (one tutorial); a bigger move peaking at about 115.6 with Position keys and a bell-shaped velocity curve (same tutorial); about 140 as a virtual camera (another) ([Cutting Recipe 3](recipes.md)). Look at the result and judge by eye.
4. Put the cut on a music beat and edit the music so the beat lands on the punch-in (R-SND-18 [B]). A hit on the cut is optional, never required.
5. Style: the word may carry a display treatment (outlined, glowing) because display words are the one place an outline belongs (R-CAP-30). Swear words are asterisked (R-CAP-41).
6. Keep a background still under any clip scaled below 100% so no black void shows (R-TOOL-13 [C]).
7. Check: no punch-in is longer than about 0.7 s; no caption covers the eyes, mouth or face (R-CAP-08).

## Procedure: a virtual second camera on a one-camera interview

1. Treat the one camera as several with crops of 1.0-1.3x: wide, mid, tight (R-CUT-23). Change the crop at every phrase boundary (1.1-2.5 s) with a hard cut, not an animated zoom (R-GFX-52: hard cuts by default).
2. For a locked shot that needs life, add a slow virtual pan timed to the music as the one deliberate fault (R-LOOK-13). An outside rebuild uses a "ZOOM" adjustment layer with Transform Position and Scale keys, zooming toward one edge and back (R-TOOL-11, tier C).
3. Check that your crop never leaves the plate's resolution budget: at 3840x2160 a 1.3x crop of the full frame is still 2954x1662, above 1080p, so no upscale; from a 1080p source it is an upscale (check sharpness).
4. Run the machine QA with `--thr 0.06`, because crop cuts are low-contrast cuts and the default 0.30 detector sees almost none of them (a one-camera trailer with 82 real cuts registered 3 at the default) ([16](../docs/16-qa-checklist.md)).

## Procedure: focus pull and blur-through

1. Blur-through: apply Gaussian Blur to the outgoing clip, Blurriness 0 at rest and about 40-50 at the soft end (outside value, tier C), Repeat Edge Pixels on; 2-4 frames; re-sharpen the new take within about 4 frames ([Cutting Recipe 5](recipes.md)).
2. Reveal: start black or defocused, pull to sharp over about 1.6 s; the host speaks over it and the clip has no sound of its own in the measured case.
3. Blur-in of a caption is a different move at 4-12 frames (R-CAP-35); do not mix up the two.

## Procedure: a scale-pop opener (outside rebuild, not seen in any measured opening)

[Cutting Recipe 7](recipes.md) describes one outside editor's opening pop (Scale 74 to 100 over about 1 s, Bezier, shutter angle 360, a clap SFX at frame 0). It is tier C and is not a DOAC device; the nearest measured devices are the blur-to-sharp opener of 0.6-0.8 s (R-CAP-39) and the bars closing over 1.3 s (R-GFX-28). Use it only if the story calls for it and the director opts in.

## Decision table: which move for which moment

| moment | use | do not use |
|---|---|---|
| the guest's emphatic word | punch-in 0.5-0.7 s on a beat | a hold past 0.7 s |
| a long answer, one camera | 1.0-1.3x crops every 1.1-2.5 s | continuous animated zoom |
| a reveal or a new person | focus pull about 1.6 s, fade up from black | whip (reserve for cards) |
| the cut from face to card or B-roll | whip or smear 0.4-1 s | a transition on every cut (R-GFX-52) |
| a genre flip on a word | small zoom with slight rotation plus a focus pull, music switch | fast percussive text over a slow emotional moment (R-SND-20) |
| a still or archive photo | frame, vignette, slow push, blur-resolve | a bare full-bleed still |
| a vulnerable moment | hold the face, no move | any punch-in (R-QA-10) |

## Common mistakes

- Holding a punch-in past about 0.7 s (R-CUT-22).
- Searching the rules for "zoom-in" and applying a review-pass rule as a camera rule, or the reverse.
- Quoting an outside scale value as DOAC's (R-TOOL-11, R-TOOL-13 are tier C).
- Animating the default caption by scale or slide (R-CAP-33).
- Using more than one imperfection per hook, or letting edits be noticed (R-QA-06).
- Skipping the background still under a scaled-down clip (R-TOOL-13).

## Evidence limits

DOAC's scale, easing, rotation angle and duration for crash zoom, Dutch angle and virtual pan are not stated by any source. Digital crop versus second camera cannot be told from stills. Speed ramps and slow motion cannot be seen in stills and none is prescribed. Hart's 0.68 s punch-in is one clip.
