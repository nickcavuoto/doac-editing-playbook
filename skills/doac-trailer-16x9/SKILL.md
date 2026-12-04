---
name: doac-trailer-16x9
description: "Build the 16:9 cold-open trailer of a DOAC-style episode. Use when the user says: cut the trailer, cold open, make the opening, episode teaser, 2-minute trailer, open loop ending, black and boom, name ident, hook then ident then value, beat map, build the dialogue foundation. Covers the numbers card (99.6-135.4 s, frame 1 guest speaking, name at 11-24 s or 36-41 s, value at 25-45 s, low point 34-84%), ending recipe, pass order and the 2022 legacy branch."
title: "Skill: doac-trailer-16x9 (the cold-open trailer, start to finish)"
summary: "Build the 99.6-135.4 s trailer in the correct order: story sheet, dialogue foundation, lock, passes, ending (open loop, sub-bass hit, 3-5 s black), machine QA and G4. Includes the beat-map table by episode type and the 2022 legacy branch."
status: "working draft, unofficial independent study"
evidence tier mix: "Beat positions, ending, pace, caption and graphics rules are A (eight measured openings, five from 2025-26, none from 2023). Build process and story craft are B (one insider). Steps marked craft default are C. Audio levels are inferred from loudness curves of delivered copies, never heard."
---

# doac-trailer-16x9

Unofficial independent study. The core product. Distils chapter [05 Cold-open trailer](../../docs/05-cold-open-trailer.md) and [trailer-16x9](../../playbooks/trailer-16x9.md); recipes [Trailer A, B, C](../../playbooks/recipes.md). Stages 4-12 of [`../../process/AGENTIC-PROCESS.md`](../../process/AGENTIC-PROCESS.md). Agent role: cut-planner (plan), then the pass skills. Needs an approved `story-plan.json` from [doac-story-harvest](../doac-story-harvest/SKILL.md).

**Source shorter than about 60 minutes?** The numbers below come from episodes of 79.5-126.3 min. For a 20-30 minute interview use the craft-default plan in [05 Cold open and trailer, "Trailers for shorter interviews"](../../docs/05-cold-open-trailer.md#trailers-for-shorter-interviews) (45-90 s; the picture-length QA FAIL is expected and gets a written reason), and the end-to-end run in [doac-orchestrator](../doac-orchestrator/SKILL.md#end-to-end-run-for-a-25-minute-interview-worked-plan).

## The numbers card

| item | value | tier and rule |
|---|---|---|
| picture length | 99.6-135.4 s, mean 116; count to the last picture frame, not the boom tail | A (R-TRL-01) |
| frame 1 | the guest in the chair, speaking (6 of 8 openings; 7 of 8 start on interview footage: "almost always", not "always"); never B-roll, anchor or announcer | A (R-TRL-05, R-TRL-06) |
| hook | no fixed length; ends where the ident starts (7-41 s, median 22 s) | A (R-TRL-08) |
| name time | 11-24 s after a claim hook; 36-41 s after a value or demo hook; before the long story | A (R-TRL-17, R-TRL-18, R-TRL-24); why it depends on the hook: [05 step 10](../../docs/05-cold-open-trailer.md#build-the-dialogue-foundation-dialogue-only-no-music-no-b-roll-no-text-b-r-trl-67-r-rol-03) |
| ident | VO line per claim with a proof shot (10-12 s) or a silent card of 2.7-3.7 s; no name lower third in a guest trailer | A (R-TRL-20, R-TRL-25) |
| value moment | one, first beat about 25-45 s; hide at least one item | A (R-TRL-26, R-TRL-28) |
| low point | between 34% and 84%, then contrast | A (R-TRL-35 to R-TRL-37) |
| pace | 5-9 shots per 10 s, median 1.0-1.4 s; slower last 30 s | A (R-CUT-01, R-TRL-40) |
| captions | beside the face on 60-70% of seconds | A (R-CAP-02, R-CAP-07) |
| near silence before the name hit | 0.2-2.7 s then +15 to +25 dB | A inferred (R-SND-07 for 0.2-2.7 s at the name pivot; R-TRL-39 gives 0.8-2.7 s before any hit or section change; [defined once](../../docs/00-start-here.md#near-silence-defined-once)) |
| ending | open loop, optional 2.75-3.6 s listening hold, hard cut to black, sub-bass hit about -15 dBFS decaying below -40 dBFS in 1.5-4 s, black 3-5 s (1.4 s minimum) | A inferred (R-TRL-48 to R-TRL-54) |
| loudness | about -15 LUFS, LRA 4-8, true peak at or below -0.5 dBTP | A (R-SND-37, R-SND-38) |

If the era is not stated, use 2025-26 (R-FMT-02). Never mix with the 2022 look. The three looks (2022 legacy, 2024 transitional, 2025-26 current) are defined once in [01](../../docs/01-format-overview.md#the-three-looks). These are targets and measured ranges; the `doac_qa.py` fail bands are set wider on purpose ([why](../../docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands)).

## Inputs

`story-plan.json`, `words.json`, all camera angles including host listening, `brief.json`, guest assets, a licensed music library.

## Steps

1. **Pick the beat map by episode type** (copy into a budget in seconds) [A/B]: expert with a method, 90-100 s, claim hook 0-15, ident VO with proof shots 15-27, long value, second loop at about 80%, mid-clause cut; celebrity life story, 115-135 s, exclusive hook 0-5 or 0-21, name card 21-36, backstory and low point 45-82, complete host question, listening hold, black 3-5 s; thesis plus numbered framework, 112 s, thesis in letterbox 0-23, name flashes 23-30, three answers with item 4 withheld at 80%; news interview, 119 s, lower third at 0.0, chronological, black 5 s then ident card; demonstration, 100 s, claim 0-8, demo 8-27, payoff 27-35, ident 41, black 1.4 s. Default for a 110 s claim-led trailer: hook 0-22, ident 22-30, value and story 30-90, final loop 90-110 [B].
2. **Build the dialogue foundation: dialogue only** (no music, B-roll or text) [B] (R-TRL-67). Frame 1 is the guest speaking. Build continuous thoughts of 15-50 s re-angled across 3-11 cuts, not strings of 3-10 s sound-bites [A] (R-TRL-33). Use [doac-cutting-and-zooms](../doac-cutting-and-zooms/SKILL.md).
3. **Place the ident** by hook type and build it as a VO line per claim with a proof shot or a silent 2.7-3.7 s card; the name is said within 2 s of the card (R-TRL-20, R-TRL-21). Component: [`../../components/name-ident-card/`](../../components/name-ident-card/).
4. **Build value, low and lift, loops.** Hide at least one item; open a new loop after each value beat (R-TRL-29); no emotion past about 26 s; slow the last 30 s to 0-3 cuts per 10 s (R-TRL-40).
5. **Run two tests on every line:** the justification test (one line each; delete what you cannot explain, R-TRL-66) and the meaning test (R-TRL-63). For a splice, cover the join with a 0.92 s black card plus hit, host line, B-roll or caption bridge (R-TRL-62, [Trailer Recipe C](../../playbooks/recipes.md)).
6. **Lock the dialogue** [C]; after lock only music, sound, text and polish change. Do the sound-off pass on the picture (R-CUT-30).
7. **Run the passes in order, each as its own sitting** [B] (R-ROL-03, R-SND-24): music ([doac-sound-design](../doac-sound-design/SKILL.md)), sound design, B-roll ([doac-broll-archive](../doac-broll-archive/SKILL.md)), text ([doac-captions-typography](../doac-captions-typography/SKILL.md)), graphics ([doac-graphics-components](../doac-graphics-components/SKILL.md)), look ([doac-colour-look](../doac-colour-look/SKILL.md)), ratios ([doac-shorts-9x16](../doac-shorts-9x16/SKILL.md)).
8. **Build the ending** [A] ([Trailer Recipe B](../../playbooks/recipes.md)): mid-clause cut if the last words are a promise; complete host question and a 2.75-3.6 s listening hold with no caption for the hardest question; host invitation for an emotional subject; a finished statement only in the 2022 look. Hard cut to black, sub-bass hit, black 3-5 s, host message 11-44 s (11-27 s in four of five, R-TRL-59; the 44 s message is the one episode measured end to end, R-EPI-01 [B]) starting within 0.3 s of the black ending (R-SND-11).
9. **Run the coverage gate** before anything heavy renders (G2, G3): `python3 qa/coverage.py init <project>` then `check`.
10. **QA and G4:** `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json` on picture end plus last black, no host message (`--thr 0.06` only for a one-camera edit; leave 0.30 for multi-camera). See [doac-qa](../doac-qa/SKILL.md); what to change when a check fails: [16](../../docs/16-qa-checklist.md#when-a-qa-check-fails).

## Era branch: 2022 legacy [A]

7.3 s bumper plus 0.7 s black, 57-60 s trailer, no captions, finished-statement ending, 1.5 s black, host "without further ado" then the title card. Run `--mode legacy`. Component [`../../components/bumper-2022/`](../../components/bumper-2022/).

## Era branch: 2024 transitional [B, one clip]

No bumper, captions burned in, about 90 s (R-TRL-03), open loop, sub-bass boom, 3 s of black, host message. Run `--mode current`: the length check FAILs (89.0 s against a 95 s floor), which is expected; write the one-line reason. It rests on one file, so say so ([01](../../docs/01-format-overview.md#the-three-looks)).

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/process/cutstats.py" project/
python3 "$DOAC_PLAYBOOK/qa/coverage.py" check project/
python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" trailer.mp4 --mode current --thr 0.06 --out report.json
```

## Outputs

`cut-plan.json` (validated; `python3 process/cutstats.py <project>` for pace, mix, host timing, onset alignment), a locked picture, the pass plans, the render, `qa-report.json`, a 9:16 cut if briefed.

## Common mistakes

- Opening on B-roll, an announcer or an anchor (R-TRL-06).
- Forcing a 3-5 s or 10-15 s hook, or a 1:30 cap (R-TRL-04, R-TRL-08).
- Giving every answer, making every beat a cliffhanger (R-TRL-28, R-TRL-51).
- Counting the boom tail as trailer length (R-TRL-01).
- Using outside rebuild values (statement counts, 30% and 80% interrupts) as rules (R-QA-18).
- Changing what the guest meant; shortening an emotional beat after pushback (R-TRL-63, R-QA-10).
- Fixing music, text and B-roll in one sitting.

## Evidence limits

Eight openings, none from 2023. No retention or click data. Levels inferred, never heard. DOAC's fonts, music genre and boom sound are unknown; choose by class and say so. Platform versions have no stated sizes.
