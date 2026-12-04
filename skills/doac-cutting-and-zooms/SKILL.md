---
name: doac-cutting-and-zooms
description: "Cut grammar for a DOAC-style edit: pace, re-angling, host reaction shots, J and L cuts, silences, splices, punch-ins, crop-as-angle, focus pulls and blur-through cuts. Use when the user says: cut this interview, make it punchier, re-angle, add reaction shots, J cut, L cut, punch-in, zoom-in, crash zoom, Dutch angle, cut on the word, too slow, too fast, fix the pacing, frankenbite, splice. Also explains that the insider's word zoom-in is a one-layer review pass, not a camera move."
title: "Skill: doac-cutting-and-zooms (cut grammar, re-angling, reactions, punch-ins)"
summary: "Procedure for the picture cut: dialogue foundation, pace by beat, re-angle every thought every 1.1-2.5 s, host reaction cutaways, overlapped sound, designed silences, covered splices, punch-ins of 0.5-0.7 s and the other scale and focus moves."
status: "working draft, unofficial independent study"
evidence tier mix: "Pace, angle, reaction and overlap rules are A (eight measured openings); the punch-in length is A on one measured clip plus the insider. Episode-body rules are B (one episode). Crash zoom, Dutch angle, virtual pan and frankenbites are insider only (B). Crop-as-angle values, overlap lead and plug-in settings are craft defaults or outside rebuilds (C)."
---

# doac-cutting-and-zooms

Unofficial independent study. Distils chapter [06 Cutting grammar](../../docs/06-cutting-grammar.md), [editing-process](../../playbooks/editing-process.md) and [zoom-ins-and-punch-ins](../../playbooks/zoom-ins-and-punch-ins.md); recipes [Cutting Recipes 1-12](../../playbooks/recipes.md). Agent role: cut-planner (`cut-plan.json`, stages 4 and 12). Used by [doac-trailer-16x9](../doac-trailer-16x9/SKILL.md), [doac-episode-body](../doac-episode-body/SKILL.md), [doac-clips-16x9](../doac-clips-16x9/SKILL.md) and [doac-shorts-9x16](../doac-shorts-9x16/SKILL.md).

## Two meanings of "zoom-in"

The insider's "zoom-in" is one focused review pass of one layer (music, sound design, B-roll, text), not a camera move [B] (R-ROL-03, R-TRL-67). Camera-scale moves are below. Do not apply a review-pass rule as a camera rule or the reverse.

## Inputs

`story-plan.json`, `words.json` with word times, the coverage map, `brief.json` (era, product).

## Steps

1. **Build the dialogue foundation first: picture and dialogue only.** Take one voice for 15-50 s per thought, not 3-10 s sound-bite strings [A] (R-TRL-33). Cut on a word onset (R-CUT-19). Remove incidental pauses in a trailer (R-CUT-20).
2. **Set the pace [A]** (R-CUT-01 to R-CUT-05): 5-9 shots per 10 s overall, aim near 7; median shot 1.0-1.4 s; 16-37% of shots at 0.5 s or less; 4-9 shots at 3 s or longer. Densest cutting belongs in the ident, proof or success montage, not in the guest talking. By beat: claim hook 8-13 cuts per 10 s; value or lesson 4-9; story with proof 8-12; success montage 11-15 with clips of 0.04-0.5 s; emotional low or ending 0-3 with holds of 4.6-10.5 s. Hold past about 4.6 s only with a reason (R-CUT-06). Count shots on frames, not a scene detector.
3. **Re-angle every continuous thought [A]** (R-CUT-07, [Cutting Recipe 1](../../playbooks/recipes.md)): phrases of 3-8 words get a new framing every 1.1-2.5 s; no framing past about 4 s. Model: 11 framings in 21 s, holds 1.1-3.8 s. Echo a run of short lines across different framings, 0.9-1.3 s each [B] (R-CUT-27). Trailer mix by shots: guest 30-52%, host 5-21%, other 16-52% (R-CUT-09).
4. **Cut host reaction shots [A]** ([Cutting Recipe 2](../../playbooks/recipes.md)): guest audio unbroken, host shot above (an L-cut in effect), 0.9-2 s, silent (R-CUT-10); first host shot at 2.4-8.3 s in 2024-26 (R-CUT-11); time after a joke, shock or reveal (R-CUT-14); a face that stands in for the viewer, never the guest reacting (R-CUT-13); frame chosen for how it plays, not when it happened [B] (R-CUT-15); never to change what the guest meant (R-TRL-63). Frequency by guest type [B] (R-CUT-12): comic or lively one per 6-10 s; reflective 11-15 s; authority or grave 30-40 s or none. Keep the guest's caption words on the host frame (R-CUT-16).
5. **Overlap sound and picture [A]** (R-CUT-18): at every speaker or source change, J-cut or L-cut; the only measured lead is 0.7 s (2022); start at 0.5-1 s and judge by ear [C].
6. **Keep only designed silences [A]** (R-CUT-21): 0.5-3 s, each carrying a picture event (reaction, fade, black, light leak, name card). Episode body does the opposite: keep guest pauses (R-CUT-34, R-ING-10).
7. **Punch-ins and scale moves** (see table). Use one deliberate imperfection per hook or sequence (R-LOOK-13).
8. **Splices and frankenbites [B]** (R-CUT-28, R-TRL-62): stitch only to fix flow, cover the join (0.92 s black plus hit, caption bridge, host line, B-roll), replay against the full answer, never change meaning (R-TRL-63). When a shot sits over audio from another take, hide the mouth [C] (R-CUT-31).
9. **Slow the last 30 s [A]** (R-CUT-05, R-TRL-40): 0-3 cuts per 10 s; end on a listening hold of 2.75-3.6 s where the ending calls for it. Let a vulnerable answer play (R-CUT-29, R-QA-10).
10. **Sound-off pass [B]** (R-CUT-30): watch the whole cut with sound off before the layer passes.
11. **Check:** `python3 process/cutstats.py <project>` (pace, mix, host timing, onset alignment); after render `python3 qa/doac_qa.py <video> --mode current --thr 0.06` (use 0.06 for crop-based cuts; the default 0.30 misses most of them). The script's pace bands (5.5-9.5 shots per 10 s, median 0.8-1.4 s) are alarms around the 5-9 target; if one fails, follow "When the pace check fails" in [06](../../docs/06-cutting-grammar.md) and [16](../../docs/16-qa-checklist.md#when-a-qa-check-fails).

## Scale and focus moves

| move | numbers | tier and rule |
|---|---|---|
| punch-in on one emphatic word | 0.5-0.7 s (measured 0.68 s, one clip plus the insider), cut on a beat, never held; craft default [C]: about 115-125% of the previous scale, 0-3 per 100 s trailer at least 20 s apart, none on a listening hold, held vulnerable answer or the slow last 30 s | A (R-CUT-22) for the length, the word and the beat; C for the rest ([punch-in decision table](../../docs/06-cutting-grammar.md)) |
| crop as an angle change | 1.0-1.3x between adjacent shots, hard cut | B (R-CUT-23) |
| blur-through cut | outgoing blur 2-4 frames, re-sharpen within about 4 frames | A (R-CUT-25) |
| focus-pull reveal | about 1.6 s, from defocus or black | A (R-CUT-25, R-LOOK-13) |
| slow push on a still | a few percent, frame plus vignette | A (R-BRL-09) |
| whip or smear to a card | 0.4-1 s | A (R-GFX-37) |
| crash zoom, Dutch angle, virtual pan | no values given | B single witness (R-CUT-24, R-CUT-26) |

Scale peaks quoted in the playbook (100.1, about 115.6, about 140) are outside rebuilds [C]; judge by eye. Keep a background still under any clip scaled below 100% (R-TOOL-13 [C]). Skip any move on a vulnerable moment.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/process/cutstats.py" project/                   # pace, mix, host timing, onset alignment
python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" trailer.mp4 --mode current --thr 0.06 --out report.json
```

## Outputs

`cut-plan.json` ([schema](../../process/schemas/cut-plan.json)), a locked dialogue foundation, notes on every splice with its cover.

## QA gates

Overall 5-9 shots per 10 s and not uniform; no framing past about 4 s; every cut inside a guest line lands on a word onset; first host shot 2.4-8.3 s; no picture and sound cut on the same frame at a speaker change; every silence has a picture event; splices covered and meaning unchanged; last 30 s at 0-3 cuts per 10 s.

## Common mistakes

- One framing carrying a whole sentence (R-CUT-07); strings of sound-bites (R-TRL-33).
- Dead air with no picture event (R-CUT-20, R-CUT-21).
- Prior-art numbers (about 84 shots, a reaction every 10-15 s): measured McConaughey is 99-100 shots, a reaction every 6.8 s.
- Applying trailer pace or silence removal to the body (R-CUT-32, R-CUT-34).
- Holding a punch-in past about 0.7 s; animating captions by scale (R-CAP-33).

## Evidence limits

Audio never heard; J and L timings come from transcripts against frames. Speed ramps and slow motion cannot be seen in stills and none is prescribed. Crop versus second camera is unresolved. No source says which scale follows which. The 0.68 s punch-in is one clip.
