---
title: "Playbook: sound design and sound style (music genre-first, near silence, the hit, the boom, loudness)"
summary: "Plan and mix the sound of a trailer, episode, clip or short: pick the genre first, audition licensed music, place entry points, drop to near silence before the name hit, thin the last 2-9 s, cut to black on a sub-bass boom, add SFX with restraint, clean the voice, and deliver at about -15 LUFS with a true-peak ceiling near -1 dBTP."
status: "working draft, unofficial independent study"
evidence tier mix: "Pivot silence, boom parameters and loudness are A, all inferred from loudness curves of delivered copies (never heard). Genre-first music, bed behaviour and pass order are B (one insider). SFX classes, limiter ceiling, boom construction and tool settings are C (craft default or outside rebuild)."
---

# Playbook: sound design and sound style

> Unofficial independent study. Every level in this page was read from loudness curves of YouTube-delivered copies; nobody listened to a stem, and DOAC's music genre, boom sound and voice chain are unknown. Choose by the class given here and say so in your notes.

**What you will make.** A sound plan and a mix: a music bed with intent, a designed near-silence before the name hit, a sub-bass boom on the cut to black, restrained SFX, a clean voice and a master at about -15 LUFS. Chapter: [10 Sound](../docs/10-sound.md); ending in [05](../docs/05-cold-open-trailer.md). Recipes: [Trailer Recipe B](recipes.md), [Cutting Recipe 12](recipes.md). Use a licensed music library; this playbook names none.

## 1. Order of work [B] (R-SND-23, R-SND-24, R-TOOL-02)

Dialogue foundation first, then music, then sound design, then B-roll, then text, then ratios. Review in passes: (1) music with the dialogue muted, so the music alone carries the tone of the words; (2) sound design with no music and no dialogue; (3) bring dialogue, music and sound design back in one at a time. Check against the one-line justification test (R-TRL-66) before release. Audio is non-negotiable: many viewers listen on a run, at the gym or on a podcast app (R-SND-25).

## 2. Choose the music genre first [B] (R-SND-01 to R-SND-05)

1. Name the genre (or a mix of two) and list its codes for fonts, B-roll and music. Examples the insider gives: a conspiracy-documentary score, a jazz score, an upbeat hip-hop-ish beat instead of neoclassical. Genre cannot be tested from levels.
2. Set the emotional target per guest: uplift for an uplifting topic; never leave the viewer feeling positive on a grim one (R-SND-04, R-STO-09).
3. Audition up to 50-60 licensed tracks in the chosen genre (an upper bound, not a quota), find moments inside them and blend emotional tones while staying in the genre (R-SND-02). Use licensed library music, not free stock (R-SND-03). For a music artist, PRs or management grant a set amount of their music; build your own B-roll and a style and let the guest or label approve the elements (R-BRL-19).
4. Do not treat an outside "cinematic violin, 100 BPM floor, 150-190 BPM for a low-energy speaker" rule as DOAC's; it is one editor's hypothesis (R-SND-05 [C]).
5. Change the music and tone at each repeat of problem-cost-solution (R-SND-19). Never run one song unchanged through a repeating structure.

## 3. Place the entry points and the pivots [A/B]

| moment | do | tier and rule |
|---|---|---|
| hook | music under the hook by default; a quiet confession hook may stay dry until the name card (floor -52 to -55 dBFS until the card, then a bed from 21.16 s) | B (R-SND-06; test dates from 2024-09) |
| name or ident pivot (claim hook 11-24 s, value hook 36-41 s) | drop to near silence for 0.2-2.7 s, then hit with a step of +15 to +25 dB. Measured: 19.8-20.9 s at -43 to -48 dBFS then -30.2 at 21.0 s; 0.2 s dropout at -66/-69 then -12 dBFS; 20.9-23.6 s at -50 to -59 then -24 | A inferred (R-SND-07 for 0.2-2.7 s at the name pivot; R-TRL-39 gives 0.8-2.7 s before any hit or section change; [near silence, defined once](../docs/00-start-here.md#near-silence-defined-once)) |
| after a high-energy run | fall to near silence and sadness (35.5-40.6 s down to -43 dBFS) | B (R-SND-22) |
| demo or reveal | pull the mix down; stretch the tension note; stop the music when the payoff lands (28.0-32.0 s at -31 to -42 dBFS) | B (R-SND-17) |
| genre flip | switch the music hard on the trigger word with a small zoom, slight rotation and a focus pull; never fast percussive text over a slow, emotional moment | B (R-SND-20) |
| text and music | fit the dialogue to the track, not the track to the dialogue: retime lines and edit the track so the hit lands on the picture (the 0.5 s punch-in) | B (R-SND-18) |

Music length: cut the music to the picture, not the reverse; end it on purpose, never abruptly or at random (R-SND-27, outside).

## 4. Build the ending sound [A, inferred] (R-SND-08 to R-SND-16, [Trailer Recipe B](recipes.md))

1. Near silence before the final hit: let the last 2-9 s before the black fall to -30 to -46 dBFS (measured 110.2-112.1 s at -41 to -46; 105-114 s at -30 to -45; 116.0-121 s at -27 to -31). A mid-clause cut has no thin passage. Optional riser: room tone climbing about +10 dB over 2.5 s with the high band rising, then the hit (one trailer: 132.5-135.0 s, about -40 to -30.5 dBFS) [B] (R-SND-16).
2. Total digital silence sits only inside the black card's tail, never in speech (R-SND-15; the only 0.2 s dropouts are at the pivot).
3. Cut to black on a sub-bass boom (R-SND-09): its first 0.25 s window reads -11.7 to -22.7 dBFS (median about -17), falls to -40 dBFS or lower within 1.5-4 s (1.5-3.0 s in most), tail running under a black card of 3.0-4.7 s. Low-frequency energy only: nearly all under 150 Hz, almost nothing above 3 kHz (R-SND-10).
4. Start the host's first sound within 0.3 s of the black ending (R-SND-11).
5. Craft default [C], not DOAC evidence: pick a sub-bass impact, low-pass it near 150 Hz, put its peak on the first black frame, check a spectrum view for energy above 3 kHz. A boom made of music or of a sine sweep cannot be told apart from the measured figures; DOAC's method is unknown.
6. Exceptions: one trailer has 1.4 s of black and tail decay only (no boom); both 2022 openings have tail decay only (R-SND-13). A 2026 variant fades the black to digital silence and hits the brand ident card (116-121 s at -27 to -31, -61.9 at 123.0 s, -95.9 at 123.75 s, hit -14.2 at 124.0 s) (R-SND-12 [B]).
7. Inside the trailer a black beat carries either a low-frequency hit at speech level (11.68 s and 77.32 s) or a level change (R-SND-14 [B]). A boom plus energetic music gears the viewer up; a single piano note suits a sad moment (R-SND-21).

## 5. SFX with restraint [C] (R-SND-32 to R-SND-36)

- SFX classes (outside): risers for tension, hits for emphasis, whooshes for transitions, camera shutters for reveals, ambience for scene. Only hits and low booms are visible in DOAC levels.
- Match SFX to the subject and to what is on screen (R-SND-33). The ledger figure "about -5 or -10 dB" is an outside editor's gain change on a downloaded SFX clip: the typed value is not visible, so the sign is unverified (a cut fits the purpose), and it is a change to the clip's own level, not a level under the dialogue (R-SND-34). No DOAC SFX or music-bed level was measured. For a starting mix (bed 8-12 dB under the dialogue, SFX 6-10 dB under its peaks, never above it; tier C, set by ear) see [SFX and music levels](../docs/10-sound.md#sfx-and-music-levels-what-is-known-what-is-not-and-a-starting-mix).
- Do not assume an audible effect on every caption pop, flash, whip or subscribe click: the measured flashes at 24.12, 24.80 and 25.40 s leave speech level with no step (R-SND-36). Do not add a pop sound by default.
- The Peak Amplitude readings (-1.5 dB, -2.5 dB) in an outside tutorial's Audio Gain dialog are the source clip's peak, not the gain typed (R-SND-35 correction).

## 6. Clean the voice [C] (R-SND-26, R-SND-42, R-SND-44)

DOAC's own chain is unknown. An outside rebuild (tier C): export the dialogue as an audio-only file, run a speech-enhancement tool (speech 90%, background 10%), put the returned file back and mute the original, raise gain, then a hard limiter (Peak, ceiling -0.1 dB, input boost 0, look-ahead 7 ms, release 100 ms) and an EQ preset with bass +2 dB. Delivered files measured true peaks of -0.5 to -2.8 dBTP (+0.1 in one), so set yours at about -1 dBTP (craft default, R-SND-39 [C]; see [peak, true peak and sample peak](../docs/00-start-here.md#peak-true-peak-and-sample-peak)). Full-episode voices sit at a near-digital floor between phrases (-78 to -89 dBFS), consistent with such a clean-up but not proof [B]. For an AI voice on an intro card: write the exact lines, run several voices and stitch the most natural bits so no single voice dominates [B] (R-SND-26).

## 7. Mix to the loudness targets

| product | integrated | LRA | true peak | rules |
|---|---|---|---|---|
| 2025-26 opening (trailer plus host message) | about -15 LUFS (-14.8 to -15.9) | 4-8 LU | at or below about -0.5 dBTP | A (R-SND-37, R-SND-38) |
| episode | about -16 to -17 LUFS (whole episode -16.5) | 9.4 | ceiling at or below -1 dBTP | B (R-DEL-02, R-EPI-19) |
| trailer against the interview | about 1 LU hotter | | | B (R-SND-40) |
| host message or sponsor read | up to 3 LU hotter (about -13.4 to -13.7) | | | B (R-SND-40, one episode) |
| Clips-channel clip | speech-only -17 to -19 LUFS; end card 4-5 dB louder | | | A (R-SND-41) |
| short | measured -17.5 (LRA 2.3) and -15.0 (LRA 6.3) | | | B |
| closing shot and end card | about -20.7 LUFS | | | B (R-EPI-19) |

One outlier opening is -23.5 LUFS on the 150 s file (-24.9 on the trailer window; cause unknown) and the 2024 one is -17.0; do not use them as the target. Set the limiter ceiling at about -1 dBTP, not -0.1 dB (craft default, leaves headroom for the lossy encode). Keep LRA narrow so speech floats at about -15 to -21 dBFS and the quiet windows are deliberate (R-SND-38).

Check the export (derived method): `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` and compare integrated LUFS, LRA and true peak. `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06` also reads loudness, boom level, decay and near-silent beats as soft checks; `python3 tools/measure.py <workdir> trailer.mp4` writes an RMS curve per 0.25 s. They read levels; they do not hear the mix (a human listen is required). The script reports true peak in dBTP when ffmpeg prints a true-peak block and otherwise a sample peak (`peak_kind` in the report), which can read up to about 1 dB lower: re-measure the delivered file in that case. Every audio finding here is "inferred from levels, not heard" (the evidence note at the top of [10 Sound](../docs/10-sound.md)).

## 8. The sound map of a 2025-26 opening (derived from measurement, audio inferred) [A/B]

1. 0 s: the guest on frame 1; a bed from the start, or a dry confession hook.
2. Name pivot: 0.2-2.7 s of near silence, then the hit.
3. Body: a bed with speech windows at -15 to -21 dBFS; no total silence.
4. Last 2-9 s: thin to -30 to -46 dBFS; optional riser.
5. Last frame: black for 3-5 s with a sub-bass hit, first window about -15 dBFS, tail under -40 dBFS in 1.5-4 s.
6. Host audio within 0.3 s of the black ending.

Track layout is a craft default [C]: dialogue on A1-A3, music on one or two tracks below, SFX below that.

## 9. Sound style by product

- Trailer: music bed, sound design, boom (this page).
- Episode body: dry. No music bed under the interview; voices near a digital floor between phrases (R-SND-42 [B]). Close with a bed under the last shot and end card: -18 to -34 dB, a lift to -11/-14 dB at the fade to black, a fade-out to -60 dB over 4.7 s (R-SND-43).
- Clip: raw interview audio, no bed (R-SND-41).
- Short: two files only; no sound design is described.
- Carousel: none.

## Hook sound by hook type

| hook | sound plan | rules |
|---|---|---|
| quiet confession or exclusive | dry hook, true gaps, near silence, bed and bass hit at the name card | R-SND-06, R-SND-07 |
| thesis or claim | continuous bed or dense speech; 0.2 s dropout then hit on the ident | R-SND-07 |
| value moment or demo | name at 36-41 s so no early pivot; pull the mix down during the reveal | R-SND-17 |
| chronological news interview | 2.9-5.6 s steady -20 to -28 dBFS under an archive montage, near silence (-50 to -59) before the flash cut at 23.7 s | R-SND-07 |
| genre flip | calm music, trigger word, hard switch, small zoom, focus pull | R-SND-20 |

## Checks

- [ ] Genre named; tracks auditioned inside it from licensed libraries; emotional target stated.
- [ ] Music pass, sound-design pass and the combined pass all heard.
- [ ] Name pivot has 0.2-2.7 s near silence then a +15 to +25 dB hit (or a deliberate dry hook).
- [ ] Last 2-9 s thinned to -30 to -46 dBFS; no digital silence inside speech.
- [ ] Boom on the first black frame with energy under 150 Hz; black 3.0-4.7 s (or a deliberate exception); host audio within 0.3 s of the black ending.
- [ ] Downloaded SFX pulled down; no SFX on every pop or flash by default.
- [ ] Export measured: about -15 LUFS, LRA 4-8, true peak at or below about -0.5 dBTP.
- [ ] Every outside value used is labelled OUTSIDE REBUILD in the project notes.

## Common mistakes

- One song under the whole trailer without changes of tone (R-SND-19).
- Leaving a downloaded SFX at full volume (R-SND-34); relying on one AI voice (R-SND-26).
- A music bed under the interview body (R-SND-42).
- Assuming a boom on every opening (R-SND-13).
- Setting the limiter ceiling at -0.1 dB (R-SND-39).
- Quoting the -1.5 and -2.5 dB readings as gain settings.
- Letting a rebuilt bed or boom run hot: lower the end boom and the bed until the 0.25 s boom window reads about -12 to -15 dBFS and the bed sits well under the speech windows, then re-measure the export (craft default [C], derived from the measured boom of about -15 dBFS in R-TRL-53). Match an off-camera interviewer's quieter audio to the guest before the mix.

## Evidence limits

Audio was never heard. Whether the boom is music or a designed hit, whether there is a bed under speech, and whether caption pops, whooshes or the subscribe click have sound are unknown. The host-message level against the trailer level is one episode.
