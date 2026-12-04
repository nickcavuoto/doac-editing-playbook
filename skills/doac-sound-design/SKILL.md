---
name: doac-sound-design
description: "Music, sound design and mix for a DOAC-style trailer, episode, clip or short. Use when the user says: pick the music, sound design, add the boom, sub-bass hit, near silence before the name, drop the music, thin the ending, mix the trailer, loudness target, LUFS, true peak, SFX, whoosh, voice clean-up, what music genre, sound style. Genre first, near silence 0.2-2.7 s then +15 to +25 dB, boom about -15 dBFS decaying below -40 dBFS, loudness about -15 LUFS."
title: "Skill: doac-sound-design (music genre first, near silence, hit, boom, loudness)"
summary: "Plan and mix sound: choose the genre first and audition licensed tracks, place entry points and pivots, drop to near silence before the name hit, thin the last 2-9 s, cut to black on a sub-bass boom, use SFX with restraint, clean the voice, and deliver at about -15 LUFS with a true-peak ceiling near -1 dBTP."
status: "working draft, unofficial independent study"
evidence tier mix: "Pivot silence, boom parameters and loudness are A but inferred from loudness curves of delivered copies; nobody listened to a stem. Genre-first music, bed behaviour and pass order are B (one insider). SFX classes, limiter ceiling, boom construction and tool settings are C (craft default or outside rebuild)."
---

# doac-sound-design

Unofficial independent study. Distils chapter [10 Sound](../../docs/10-sound.md) and [sound-design-and-style](../../playbooks/sound-design-and-style.md); [Trailer Recipe B](../../playbooks/recipes.md). Agent role: sound-designer (`sound-plan.json`, stage 7). Agents cannot hear: every sound claim carries a method (measured, listened, or read) and the listen pass is human. Use a licensed music library; name none. Delivery loudness is in [doac-export-delivery](../doac-export-delivery/SKILL.md).

## Inputs

The locked picture and `cut-plan.json`, `story-plan.json` (tone, genre, name pivot time, final loop cut type), a licensed music library and SFX source, `brief.json` (era).

## Steps

1. **Pass order [B]** (R-ROL-03, R-SND-23, R-SND-24): dialogue foundation, music (listen with the dialogue muted), sound design (no music, no dialogue), then all three together. Audio is not optional (R-SND-25).
2. **Choose the genre first** [B] (R-SND-01 to R-SND-05): name the genre and list its codes for fonts, B-roll and music. Set the emotional target per guest: uplift for an uplifting topic, never leave a grim one feeling positive (R-SND-04). Audition up to 50-60 licensed tracks (an upper bound, not a quota), find moments inside them, blend tones inside the genre (R-SND-02, R-SND-03). Change music and tone at each repeat of problem-cost-solution (R-SND-19). An outside tempo-floor rule is one editor's hypothesis (R-SND-05 [C]).
3. **Place pivots [A/B]:** music under the hook by default; a quiet confession hook may stay dry (floor -52 to -55 dBFS) until the name card (R-SND-06). **At the name or ident pivot drop to near silence for 0.2-2.7 s, then hit with a step of +15 to +25 dB** [A] (R-SND-07 for 0.2-2.7 s at the name pivot; R-TRL-39 gives 0.8-2.7 s before any hit or section change; [near silence, defined once](../../docs/00-start-here.md#near-silence-defined-once)): measured -43 to -48 dBFS for about 1 s then -30.2; or a 0.2 s dropout at -66/-69 then -12 dBFS. After a high-energy run fall to near silence (R-SND-22). Demo or reveal: pull the mix down, stop the music when the payoff lands (R-SND-17). Genre flip: switch music hard on the trigger word (R-SND-20). Fit the dialogue to the track so the hit lands on the picture, for example the 0.5 s punch-in (R-SND-18).
4. **Build the ending sound [A, inferred]** (R-SND-08 to R-SND-16, [Trailer Recipe B](../../playbooks/recipes.md)): thin the last 2-9 s to -30 to -46 dBFS; optional room-tone riser about +10 dB over 2.5 s [B] (R-SND-16); total digital silence only inside the black tail, never in speech (R-SND-15). **Cut to black on a sub-bass boom** (R-SND-09, R-SND-10): first 0.25 s window -11.7 to -22.7 dBFS (median about -17), below -40 dBFS within 1.5-4 s, nearly all energy under 150 Hz and almost none above 3 kHz, tail under a black card of 3.0-4.7 s. Host audio starts within 0.3 s of the black ending (R-SND-11). Craft default [C]: sub-bass impact low-passed near 150 Hz, peak on the first black frame. Exceptions: 1.4 s black with tail decay only; both 2022 openings tail decay only (R-SND-13); a 2026 variant fades to digital silence then hits the brand card (R-SND-12 [B]).
5. **SFX with restraint [C]** (R-SND-32 to R-SND-36): classes are risers, hits, whooshes, shutters, ambience; only hits and low booms are visible in levels. Match to subject and screen. The ledger's "about -5 or -10 dB" is an outside editor's gain change on the downloaded clip, sign unverified (a cut fits the purpose), not a level under the dialogue (R-SND-34); no DOAC SFX or bed level was measured. Starting mix, tier C, set by ear: bed 8-12 dB under the dialogue, SFX 6-10 dB under its peaks, never above it ([SFX and music levels](../../docs/10-sound.md#sfx-and-music-levels-what-is-known-what-is-not-and-a-starting-mix)). No sound on every caption pop or flash by default: measured flashes leave speech level with no step (R-SND-36).
6. **Clean the voice [C]** (R-SND-26, R-SND-42, R-SND-44): DOAC's chain is unknown. An outside rebuild runs speech enhancement (speech 90%, background 10%), gain, a hard limiter and bass +2 dB EQ. Set your ceiling at about -1 dBTP, not the rebuild's -0.1 dB (R-SND-39). For an AI voice on an intro card: write the lines, stitch several voices (R-SND-26 [B]).
7. **Mix to targets** (table below), then measure the export.

| product | integrated | LRA | true peak | tier |
|---|---|---|---|---|
| 2025-26 opening | about -15 LUFS (-14.8 to -15.9) | 4-8 LU | at or below about -0.5 dBTP | A (R-SND-37, R-SND-38) |
| episode | about -16 to -17 LUFS | 9.4 measured | ceiling at or below -1 dBTP | B (R-DEL-02, R-EPI-19) |
| host message or sponsor read | up to 3 LU hotter | | | B (R-SND-40, one episode) |
| trailer against the interview | about 1 LU hotter | | | B (R-SND-40) |
| clip (speech only) | -17 to -19 LUFS, end card 4-5 dB louder | | | A (R-SND-41) |
| short | -17.5 (LRA 2.3) and -15.0 (LRA 6.3) | | | B |
| closing shot and end card | about -20.7 LUFS | | | B (R-EPI-19) |

8. **By product:** trailer, bed plus designed ending; episode body dry, no bed (R-SND-42), closing bed under the last shot (R-SND-43); clip raw interview audio (R-SND-41); short and carousel, no sound design described.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir mix.mp4 0.06            # loudness, silence, black
python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" trailer.mp4 --mode current --thr 0.06
```

## Outputs

`sound-plan.json` ([schema](../../process/schemas/sound-plan.json)), a track layout (dialogue on A1-A3, music below, SFX below that [C]), a loudness read-out.

## QA gates

Genre named; near silence then +15 to +25 dB (or a deliberate dry hook); last 2-9 s thinned; boom on the first black frame; black 3.0-4.7 s or a deliberate exception; host audio within 0.3 s; SFX pulled down; export measured. `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06` reads loudness, boom level, decay and near-silent beats as soft checks; `python3 tools/measure.py <workdir> trailer.mp4` writes an RMS curve per 0.25 s; `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` prints integrated, LRA and true peak. These read levels; a human must listen.

## Common mistakes

- One song through the whole trailer with no change of tone (R-SND-19).
- A music bed under the interview body (R-SND-42).
- Assuming a boom on every opening (R-SND-13); a limiter at -0.1 dB (R-SND-39).

## Evidence limits

Audio was never heard. Whether the boom is music or a designed hit, whether a bed sits under speech, and whether pops carry sound are unknown. Every audio finding is inferred from levels of delivered copies, not heard. One opening is -23.5 LUFS on the 150 s file (-24.9 on the trailer window, outside the QA band) and the 2024 one -17.0; do not use them as the target.
