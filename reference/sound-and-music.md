---
title: Sound And Music
summary: Sound and music rules (R-SND): genre-first music, near-silence then hit, boom on black, loudness
status: evidence ledger; every rule carries a tier (A/B/C) and a basis
---

# Sound and music   (SOP section S10)

## What this chapter covers and how sure we are

Evidence base: (1) loudness, silence, black and 0.25 s RMS data measured on eight real DOAC openings (Adesanya 2022-03, Grover 2022-05, Greene 2024-03, McConaughey 2025-09, Pearlman 2025-10, Tomlinson 2025-10, Hart 2025-11, Zelenskyy 2026-10), on four Clips-channel and Shorts files, and on the full 2:06:15 McConaughey episode; (2) the insider, DOAC trailer lead, one insider witness across four interviews; (3) outside analysts and tutorial makers (3v4N, 4tpm, mkpt, OZv9), whose settings are their own rebuilds.
**Read every tier A on a sound event in this file as "A, inferred from levels, not heard".** Loudness, loudness range and peak are measurements of the delivered file; the silences, hits, booms and decays are inferred from level curves.

**Nobody on this project has heard any of the audio.** Everything said about DOAC sound is INFERRED from level curves (`rms_db_025s`, 0.25 s windows), the ffmpeg `silence` and `black` lists, and integrated loudness. We can see that a hit exists, how loud, how long, and under which frequency band; we cannot say what instrument, what genre, or whether a bed sits quietly under speech. Rules about genre, instruments, fades and glue strings are insider or outside claims, tier B or C, never A.
Strongest findings: the sub-bass boom on the cut to black (4 of 6 openings from 2024 on); a near-silence then a hit at the name moment (4 clips); delivered loudness of about -15 LUFS with LRA 4-7 in 2025-26; a dry, gated full-episode body with no bed.
Gaps: no listening; the brief's "caption word-pop", "whoosh" and "subscribe click" sounds have no measurement behind them; music-versus-dialogue balance cannot be separated from levels; one full episode only; one opening has an unexplained -23.5 LUFS.
Correction: the "Peak Amplitude" numbers in the Premiere Audio Gain dialog (-1.5 dB for the clap, -2.5 dB for the shutter, -0.3 dB and 0.2 dB in 4tpm) are the MEASURED peak of each clip, not the gain the editor typed. Only 4tpm's "Adjust Gain by -25 dB" is a typed value.
The old `rms_db_per_sec` field was cumulative and is removed; nothing here uses it.

## Measured loudness and level events per clip

Integrated figures come from the delivered 150 s files (trailer plus the host message that follows, so they are not trailer-only). Medians and percentiles are recomputed from `rms_db_025s` over the trailer window only (windows below -100 dBFS dropped); the per-clip medians agree within 1 dB except Tomlinson, where the 0.1 s read gave about -27.

| clip (era) | integrated LUFS / LRA / true peak dBTP | trailer 0.25 s RMS dBFS: median (p10 / p90) | black spans inside the trailer window (s) | json `silence` inside the trailer | end-of-trailer audio event |
|---|---|---|---|---|---|
| Adesanya (2022-03) | -14.1 / 6.4 / +0.1 | -15.7 (-19.0 / -13.5), window 8.0-65.5 | 7.32-8.00; 37.60-37.76; 44.48-45.08; 51.28-51.88; 66.08-67.56 | none | no hit: -15.4 at 66.0 falling to -41.6 at 67.0 |
| Grover (2022-05) | -17.5 / 6.2 / -0.7 | -19.9 (-27.1 / -15.9), window 8.36-68.04 | 7.64-8.36; 21.12-22.44; 68.04-69.52 | none | no hit: -17.5 at 68.0 falling to -33.7 at 69.5 |
| Greene (2024-03) | -17.0 / 6.0 / -2.8 | -21.2 (-26.8 / -17.4), window 0-89.0 | 11.68-12.60; 77.32-78.32; 89.0-92.04 (39.96-40.24 is a dark curtain, not black) | none | boom: -18.6 at 89.0, -40.8 at 92.0 |
| Hart (2025-11) | -15.2 / 5.6 / -0.9 | -18.9 (-24.9 / -15.0), window 0-135.4 | 135.4-138.6 | none | riser then boom: -40.1 at 132.75, -30.5 at 135.0, -15.5 at 135.25, -45.1 at 138.0 |
| Tomlinson (2025-10) | -23.5 / 9.5 / -1.5 | -30.5 (-39.9 / -24.5), window 0-114.5 | 14.60-15.08; 39.60-39.68; 114.52-119.20 | 4.02-4.80; 11.44-11.95 (hook); 117.71-119.28 (inside the black) | boom: -22.7 at 114.5, -71.8 at 119.0 |
| McConaughey (2025-09) | -15.0 / 5.0 / -1.1 | -19.0 (-25.6 / -15.8), window 0-112.2 | 62.12-62.28; 106.68-106.88; 112.2-116.32 | none | hit: -42 lull to 112.0, -11.7 at 112.25, -44.8 at 115.5 |
| Pearlman (2025-10) | -14.8 / 4.3 / -0.5 | -18.4 (-25.0 / -15.6), window 0-99.6 | 99.6-101.0 | none | no boom: -22.2 at 99.0 falling to -35.3 at 100.75 |
| Zelenskyy (2026-10) | -15.9 / 7.6 / -0.9 | -19.4 (-29.5 / -15.4), window 0-118.75 | 23.42-23.71; 93.67-93.88; 118.75-123.92 | 22.87-23.36; 122.54-124.10 (inside the black) | no boom: -27 falling to -96 at 123.75, then a hit of -14.2 at 124.0 on the DOAC card |

Other delivered files (the clips, shorts and the full episode):

| file | integrated LUFS / LRA / TP | note |
|---|---|---|
| Clips channel, Adesanya clip 5:20 (2022) | -17.2 / 4.1 / -0.3 | speech-only master; 9.5 s end card runs about 4-5 dB hotter than the dialogue (mean -16.7 dB against -21.0 dB; -14.0 LUFS over the card) |
| Clips channel, Grover clip 4:07 (2023) | -18.6 / 4.9 / -1.0 | same end-card pattern (-16.8 dB against -22.2 dB) |
| Short (interview excerpt, 92 s) | -17.5 / 2.3 / -0.1 | no pause of any length detected |
| Short (tips, 67 s) | -15.0 / 6.3 / +0.1 | nine 0.26-0.9 s pauses kept |
| Full McConaughey episode, 2:06:15 | -16.5 / 9.4 / about -3 per segment | trailer segment -15.5 / 4.5; host solo intro -13.7 / 3.6; interview -16.2 to -16.8 / 8.4-10.0 per 10 min; Pipedrive read -16.3 / 2.3; Vanta and Stan reads -13.4 / 2.7 and 2.0; end card segment -20.7 / 8.4 |

## Rules

| id | rule | tier | basis | evidence | conditions |
|---|---|---|---|---|---|
| R-SND-01 | Choose the trailer's genre first (horror, rom-com, thriller, conspiracy documentary, comedy), list that genre's codes for fonts, B-roll and music, then choose music for that genre. | B | Insider (single witness) | DeDV #70 @0:56:55 and @1:03:38 (Kiriakou as a conspiracy documentary, an episode scored as jazz, Van Edwards upbeat with a hip-hop-ish beat instead of neoclassical); -IT2 part2 #22 @1:38:21 | Cannot be tested from levels: genre is not visible in RMS. Genre is the insider's stated driver of fonts, B-roll and music together. |
| R-SND-02 | Audition up to 50-60 licensed tracks per trailer inside the chosen genre, then blend emotional tones while staying in the genre. | B | Insider | DeDV #71 @0:57:56 | "Up to" is an upper bound, not a quota. Library level has improved from low budget to higher over the years (DeDV #69). |
| R-SND-03 | Use licensed library music, not free stock. Musicbed and Artlist are the insider's named sources (single witness); outside tutorials name other subscription libraries, which this playbook does not list. | B | Insider, outside consistent | -IT2 part2 #62 @2:33:20 (Musicbed, Artlist); DeDV #69 @0:56:20 (licensed, not free stock); 4tpm @0:06:37 (subscription libraries named); OZv9 @0:24:47 (the same); mkpt1 @0:10:22 (a library panel inside the editor) | For a music artist, PRs or management grant a set amount of their music (DeDV #43 @0:36:35). |
| R-SND-04 | Set the music's emotional target per guest: uplift for an uplifting topic, never leave the viewer feeling positive on a grim one. | B | Insider | 4xBk c05.5 @0:23:41-0:24:21 (Brunson uplifting; Jacobsen must not feel positive); DeDV #78 @1:03:38 (lighter music tells the viewer to expect fun while learning) | Same as R-TRL-41. Not measurable. |
| R-SND-05 | Treat "cinematic violin", a 100 BPM floor and 150-190 BPM for a low-energy speaker as one outside editor's hypotheses, and test them. | C | Outside claim | OZv9 @0:22:52-0:24:22; he tells students to test other BPMs and instruments @0:24:47 | His own long-form lecture videos, not DOAC. The insider's genre-first method (R-SND-01) names hip-hop-ish, jazz and conspiracy scores, so one instrument does not fit all. mkpt1 tiles show Epidemic tracks at 128 and 122 BPM (read from small text). |
| R-SND-06 | Put music under the hook by default; keep a quiet confession hook dry until the name card. | B | Insider test, one measured counter-case | 4xBk c07.7 @0:32:21 (music from the hook helped retention; effect size not given); Tomlinson 0-20.5 s floor -52 to -55 dBFS (true gaps), bed from 21.16 | The insider test dates from 2024-09. Tomlinson (2025-10) is the quiet-confession type (-32 dBFS opener, R-TRL-15). In the other openings a quiet bed under speech cannot be excluded or confirmed from levels. |
| R-SND-07 | At the name or ident pivot, drop to near silence for 0.2-2.7 s, then hit with a step of +15 to +25 dB. In Tomlinson the hit is the start of a continuous bed. | A | Measured (audio inferred), insider consistent | Tomlinson 19.8-20.9 s at -43 to -48 dBFS, then -39.8 (20.75), -30.2 (21.0), -24.5 (21.5); 0.1 s read +21 dB in 0.3 s, energy mostly under 150 Hz; McConaughey 23.3-23.5 s at -66/-69 then -12 at 23.5 (cut to the ident); Zelenskyy 20.9-23.6 s at -50 to -59 then -24 at 23.7 (orange flash cut); Grover 40.0 s -43.4 then -21.5 at 40.75 (light leak); the Tomlinson measurement lists the insider's "cut to hard music" as confirmed (DeDV, time not given there) | Same event as R-TRL-22 and R-TRL-39. Whether it is a hit, a drop of a track or a bed starting is inferred.. |
| R-SND-08 | Thin the mix before the final hit: let the last 2-9 s before the black fall to -30 to -46 dBFS, then hit. | A | Measured (audio inferred) | McConaughey 110.2-112.1 s at -41 to -46; Tomlinson 105-114 s, the quietest passage, -30 to -45; Hart room tone -40.1 at 132.75; Zelenskyy 116.0-121 s at -27 to -31 | Greene cuts mid-clause with no thin passage (levels -20 to -21 until 90.0). R-TRL-52 holds the shot on the listening guest for 2.75-3.6 s over this. |
| R-SND-09 | Cut to black on a sub-bass boom. Its first 0.25 s window reads -11.7 to -22.7 dBFS (median about -17), it falls to -40 dBFS or lower within 1.5-3.0 s, and the tail runs on under a black card of 3.0-4.7 s. | A | Measured (audio inferred) | Greene 89.0 s -18.6, -40.8 at 92.0 (black 3.04 s); Hart 135.25 s -15.5, -40.7 at 137.5 (black 3.2 s); Tomlinson 114.5 s -22.7, -40.9 at 116.0 then -71.8 at 119.0 (black 4.68 s); McConaughey 112.25 s -11.7, -39.8 at 115.0 (black 4.12 s) | Only 4 of 6 openings from 2024 on. Pearlman and 2022 have none (R-SND-13). Matches R-TRL-53 and R-TRL-54 on the same data. Nobody has heard it.. |
| R-SND-10 | Build the boom as low-frequency energy only: nearly all of it under 150 Hz, almost nothing above 3 kHz. | A | Measured (spectral, from the measurements) | Greene 11.8 s, 77.4 s and 89.0 s (the under-150 Hz band equals full band at 89.0); Hart 135.25 s (0.1 s read: rms -8.8, peak -3.1, all under 150 Hz); Tomlinson 114.6 s (under 150 Hz, near nothing above 3 kHz) | Three clips. A boom made of music or a sine sweep cannot be told apart from these figures. |
| R-SND-11 | Start the host's or the ident's first sound within 0.3 s of the black ending. | A | Measured (audio inferred) | Greene black ends 92.04, host at 92.25 (-22.3 dBFS window); Hart black ends 138.6, host -17.2 at 138.5; Tomlinson black ends 119.2, host -25.1 at 119.25; McConaughey black ends 116.32, host -14.4 at 116.0 (about 0.3 s before the picture returns) | After the black the 2024-26 clips go to the host message (R-TRL-59); the tail level at the end of the black is -40 to -72. |
| R-SND-12 | A 2026 variant: let the black fade to digital silence, then hit the DOAC card. | B | Measured, one clip | Zelenskyy 116-121 s at -27 to -31, -61.9 at 123.0, -95.9 at 123.75, then -14.2 at 124.0 on the card; json silence 122.54-124.10 | Newest opening, 2026-10. (R-GFX-05). |
| R-SND-13 | Do not assume a boom: Pearlman (2025-10), Adesanya and Grover (2022) show only a tail decay or a short fall over the black. | A | Measured (audio inferred) | Pearlman 99.6-101.0 black, -22 to -35 dBFS, speech resumes at 101.0; Adesanya -15.4 to -41.6 over 66.0-67.0; Grover -17.5 to -33.7 over 68.0-69.5 | Pearlman has the shortest black (1.4 s). The 2022 endings finish on a spoken statement (R-TRL-57). |
| R-SND-14 | Sound a black beat inside the trailer: either a low-frequency hit at speech level or a level change. | B | Measured, two clips with different behaviour | Greene 11.68 and 77.32 s: sub-bass events with almost no energy above 3 kHz at speech level (-18 to -23 dBFS windows); Adesanya 44.48-45.08 s audio continues with a peak of -8 to -10 (about 6 dB over the speech), 51.28-51.88 s dips to -27/-30 | Greene's 11.68 black hides a splice (R-TRL-16). Different events, so B.. |
| R-SND-15 | Let total digital silence sit only inside the black card's tail; never let speech passages drop to silence. | A | Measured (audio inferred) | json `silence` inside the trailer picture: none in Greene, Hart, McConaughey, Pearlman, Adesanya, Grover; Tomlinson 117.71-119.28 and Zelenskyy 122.54-124.10 are inside the black; 0.2 s dropouts only at the pivot (McConaughey 23.3-23.5) | Tomlinson's two json silences at 4.02-4.80 and 11.44-11.95 are 0.5-0.8 s word gaps in a dry hook (-53 to -56 dBFS). |
| R-SND-16 | Add a short riser into the last hit: let the room tone climb about 10 dB over 2.5 s, with the high band rising, then hit. | B | Measured, one clip (inferred) | Hart 132.5-133.0 s about -40, 135.0 s -30.5 dBFS, high band rising, impact at 135.25 | Greene shows no steady rise in the 13 s before 89.0. Outsiders name risers as "tension" (4tpm @0:13:42; mkpt1 @0:14:02). |
| R-SND-17 | Play a demo or reveal with the mix pulled down; stretch the music note that carries the tension, and stop the music when the payoff lands. | B | Insider, one measured level dip | DeDV #62 @0:52:56, #72 @0:58:20 (grating strings held, close-up on the smile, music stops when the card turns); Pearlman 28.0-32.0 s at -31 to -42 dBFS while both are silent, -15 at 33.0 s | The dip is measured; "music stops" is the insider's account. The tool he names is Premiere's generative extend (Recipe S4). |
| R-SND-18 | Fit the dialogue to the track, not the track to the dialogue: stock music is not made for the trailer, so retime lines and edit the track so the hit lands on the picture. | B | Insider | DeDV #68 @0:55:52 (crammed a line to fit the music); @1:14:00-1:14:23 ("quitting" punch-in of about 0.5 s, music adjusted so the hit lands) | Hart's measured shot is 0.68 s (84.08-84.76). |
| R-SND-19 | Change the music and tone at each repeat of problem-cost-solution. | B | Insider | 4xBk c09.3 @0:41:47; RRgI @0:06:01 | R-TRL-55. Only Tomlinson shows a bed change point in levels (21.16); the rest cannot be read. |
| R-SND-20 | For a deliberate genre flip, switch the music hard on the trigger word and add a small zoom with slight rotation and a focus pull. | B | Insider | -IT2 part2 #25-#26 @1:40:21-1:42:42 (romantic French music and pink B-roll, then a one-word retort: music goes harder, faster, angrier) | R-TRL-42. Not measured in the eight openings. Do not use fast percussive text over a slow, emotional moment (#28). |
| R-SND-21 | Use a boom plus energetic music to gear the viewer up, and a single piano note on a sad moment. | B | Insider | 4xBk c07.6 @0:31:41-0:32:21; mkpt1 @0:02:41 relays it | Single witness. The boom exists in the measurements (R-SND-09); a single piano cannot be seen in levels. |
| R-SND-22 | After a high-energy run, fall to near silence and sadness for contrast. | B | Insider, partly measured | 4xBk c04.4 @0:16:41-0:17:21 (Grover: high energy, then tears, near silence); Grover 35.5-40.6 s falls to -43 dBFS (0.8-1.0 s gap after "darker than that"), then -21.5 at 40.75 | Same trailer cannot be confirmed: the measurement does not mention tears. |
| R-SND-23 | Run the music pass with the dialogue muted: the music alone must carry the tone of the words. Then run the sound-design pass with no music and no dialogue, then bring all three back in. | B | Insider (single witness), two interviews | 4xBk c10.8-c10.9 @0:49:09-0:49:29; RRgI @0:07:23-0:07:43 | One witness. Mkpt1 tells the same habit: turn the picture off when working on sound (@0:09:23). |
| R-SND-24 | Cut the dialogue foundation first, then add music, then sound design, then B-roll, then text. | B | Insider | 4xBk pipeline @0:48:49-0:49:29; RRgI @0:06:42-0:07:43; mkpt1 @0:11:04 (find the music before effects; SFX come last because they match picture) | R-TRL-67. |
| R-SND-25 | Treat audio as non-negotiable: many viewers listen on a run, at the gym or on Spotify. | B | Insider | DeDV #25 @0:20:23 | Importance weighting of audio plus video is 10 (DeDV @0:17:04-0:22:23). |
| R-SND-26 | When an AI voice reads the intro card, write the exact lines, make several voices read them, and stitch the most natural bits so no single voice dominates. | B | Insider | -IT2 part2 #40-#41 @1:59:47-2:00:37 (about 10 s card; ElevenLabs is named as a tool @2:33:20 but not tied to this task) | The use of ElevenLabs for this is tier C. mkpt1's own version: script by Claude, voice by ElevenLabs (outside, Recipe S8). |
| R-SND-27 | Edit the music clip so it has a distinct start and ends on purpose, never cut off at random. | C | Outside claim | 4tpm @0:06:57-0:07:17 (an abrupt ending is jarring; trimmed music clip visible on the timeline) | In DOAC the end is the boom into black (R-SND-09), which is a deliberate ending. |
| R-SND-28 | When the energy jumps, fade out the old song and put a riser into an impact into the next, higher-intensity song. | C | Outside rebuild | mkpt1 @0:12:46-0:13:35 (his own intro, before a question about getting into AI) | His build, not DOAC's. Same shape as R-SND-16 at the ending. |
| R-SND-29 | Join two songs with a high string on its own track across the join, with a long fade-in on the second song and a gap before it. | C | Outside rebuild | mkpt1 @0:11:45-0:12:46; timeline (curved fade handles on A2 and A3) | He says copy the psychology (song one, song two, something that connects them), not his fades (@0:12:26). Changing songs through the intro is "the most important audio skill" to him (@0:11:24). |
| R-SND-30 | For a funny moment right after a high-energy section, remove the music entirely, then fade the earlier music back in. | C | Outside rebuild | mkpt1 @0:13:40-0:14:22 | No DOAC opening shows it; level data cannot say. Kevin-Hart-type jokes are measured only as speech. |
| R-SND-31 | Ask the podcast's overall tone first: minimal and modern for business, upbeat and punchy for entertainment. | C | Outside claim | 4tpm @0:05:56-0:06:17 (rocky track for a car-dealer story @0:06:17) | Her taste, not a DOAC rule. |
| R-SND-32 | Know the SFX classes: risers for tension, hits for emphasis, whooshes for motion on transitions, camera shutters for reveals, ambience for scene. | C | Outside claim | 4tpm @0:13:42-0:14:04; mkpt1 @0:14:02 (risers, impacts, hits, whooshes) | Only hits and low booms are visible in DOAC levels. Whooshes, shutters and ambience are not shown by any measurement. |
| R-SND-33 | Match SFX to the subject (car revving, key scratch; cash register for money) and to what is on screen. | C | Outside claim | 4tpm @0:14:30; mkpt2 @0:26:20 (typing sound under a clicking robot, his build) | Craft default. |
| R-SND-34 | Pull downloaded SFX down on import (Audio Gain, Adjust Gain by about 5 or 10 dB; the sign is unverified, a cut is the reading that fits the purpose) so they do not mask the dialogue, then judge by ear. It is a change to the clip's own level, not a level relative to the dialogue. | C | Outside claim | 4tpm @0:15:00-0:15:20 (transcript garbled, the minus sign lost; demo SFX peak 0.2 dB) | The typed value is not visible. Measured DOAC SFX levels are unknown, and so is the trailer music-bed level: a labelled craft-default starting mix is in docs/10-sound.md (tier C). |
| R-SND-35 | A rebuilt opening used a sharp clap at frame 0 plus a soft piano note, and a camera-shutter click per digit on a 1-2-3 counter. | C | Outside rebuild | 3v4N @0:02:28-0:02:48 (Pixabay clap, piano note), @0:05:41 (three staggered shutter clicks) | Oskar's reading of "the original opening sound" of one DOAC clip; not verified. The -1.5 and -2.5 dB readings are the source files' peaks, not the gain set. |
| R-SND-36 | Do not assume an audible effect on every caption word-pop, flash cut, whip or the subscribe click. | C | Craft default, measurement silent | McConaughey flashes at 24.12, 24.80, 25.40 s leave speech level (-11 to -20 dBFS) with no step; Pearlman whip hit "cannot be confirmed"; Adesanya bumper: the click is a visual cursor animation at 0.9-3.5 s over the host's voice | No source measures word-pop, whoosh or subscribe-click audio. See Gaps. |
| R-SND-37 | Deliver a 2025-26 opening at about -15 LUFS integrated (range -14.8 to -15.9), LRA 4-8, true peak at or below about -0.5 dBTP. | A | Measured | Hart -15.2 / 5.6 / -0.9; McConaughey -15.0 / 5.0 / -1.1; Pearlman -14.8 / 4.3 / -0.5; Zelenskyy -15.9 / 7.6 / -0.9 | Four of five 2025-26 openings. Tomlinson is -23.5 / 9.5 / -1.5 (8 LU quieter; upload mix or era unknown). 2024: -17.0. 2022: -14.1 and -17.5. Figures cover trailer plus host message. |
| R-SND-38 | Keep the opening's loudness range narrow: LRA 4-7 LU, so the speech floats at about -15 to -21 dBFS and the quietest windows are deliberate. | A | Measured | LRA Pearlman 4.3, McConaughey 5.0, Hart 5.6, Greene 6.0, Grover 6.2, Adesanya 6.4 (Zelenskyy 7.6, Tomlinson 9.5); trailer medians -18.4 to -21.2 dBFS in five of the 2024-26 clips | Zelenskyy is wider on purpose (near-silences). Whole-episode LRA is 9.4. |
| R-SND-39 | Set the limiter ceiling at about -1 dBTP, not -0.1 dB. | C | Craft default, disagreement with 3v4N | Delivered true peaks: Greene -2.8, Tomlinson -1.5, McConaughey -1.1, Hart -0.9, Zelenskyy -0.9, Grover -0.7, Pearlman -0.5; Adesanya +0.1; full-episode segments about -3 dBTP | 3v4N's Hard Limiter reads Maximum Amplitude -0.1 dB, hotter than DOAC's delivered files. -1 dBTP leaves headroom for the lossy encode (craft default, not DOAC evidence). |
| R-SND-40 | Make the trailer about 1 LU hotter than the interview body, and a solo host message or sponsor read up to 3 LU hotter. | B | Measured, one episode (plus Greene) | McConaughey full episode: trailer segment -15.5, interview -16.2 to -16.8, host solo intro -13.7, Vanta and Stan reads -13.4 (Pipedrive -16.3); Greene host message +3.7 dB over the trailer median | One episode. My rough recompute over the post-black windows shows the host message louder in Tomlinson, Greene, McConaughey and Pearlman (1.3-4.0 dB) and quieter in Hart, Zelenskyy and Grover (2.6-3.7 dB). Not a rule for all clips. |
| R-SND-41 | Give a Clips-style cut raw interview audio with no bed, a speech-only master of -17 to -19 LUFS, and an end card that runs 4-5 dB louder. | A | Measured, two files | Clips Adesanya -17.2 / 4.1 / -0.3; Clips Grover -18.6 / 4.9 / -1.0; end-card mean -16.7 and -16.8 dB against -21.0 and -22.2 dB speech; `silence` shows breaths kept (29 and 56 spans) | That the end card is music is inferred. Shorts differ: -17.5 / 2.3 and -15.0 / 6.3. |
| R-SND-42 | Keep the full-episode body dry: no music bed under the interview, and clean voices to a near-digital floor between phrases. | B | Measured, one episode | McConaughey: 509 spans of at least 1 s below -45 dB (823 s, 11.1% of the interview, median 1.4 s, longest 6.3 s); about 30% of 100 ms windows below -45 dBFS; floor -78 to -89 dBFS; none in the trailer, host intro or reads | The cleaning method is not visible (C). 3v4N's Enhance Speech chain (Recipe S5) is consistent with a floor that low but is not proof. |
| R-SND-43 | Close the episode with a bed under the last shot and end card: -18 to -34 dB, a lift to -11/-14 dB at the fade to black, a fade-out to -60 dB over 4.7 s. | B | Measured, one episode (music inferred) | McConaughey 7550-7574.7 s: 2 s of -70 to -80 dB, then -21.4 (7552), -18.7 (7560), -14.9 (7565), -26.1 (7567), -31.4 (7570), -52 (7574) per second | "[Music]" is the only caption the earlier prior-art file records at the trailer end (1:52); the end-card sound cannot be named without listening. |
| R-SND-44 | If you clean the dialogue, do it in this order: export the dialogue, run a speech-enhancement pass, put it back, raise the gain, then limiter, vocal EQ and a small bass boost. | C | Outside rebuild | 3v4N @0:01:27-0:02:07 (Enhance Speech 90% speech, 10-15% background; Hard Limiter; Parametric Equalizer "Vocal Enhancer"; Bass +2.0 dB) | Oskar's chain for a DOAC-style clip, not DOAC's. A floor near -80 dBFS between phrases in the full episode (R-SND-42) is consistent with such a clean-up, not proof. Values in Recipe S5. |

## Recipes

Source labels: DOAC method = the insider describes it, no values; derived = built by this project from measured output, method not DOAC's; outside rebuild = another editor's own settings, not DOAC's.

**S1. Trailer sound passes (DOAC method, process-level; insider, single witness).** Source: 4xBk c10 @0:48:49-0:49:29; RRgI @0:06:42-0:07:43; -IT2 part2 #10-#12.
1. Read the whole transcript; choose the story template; cut the dialogue foundation to length.
2. Music pass: add the music and listen with no dialogue; the music alone must carry the tone of what is said.
3. Sound-design pass: mute music and dialogue and listen to the sound design alone; then bring dialogue, music and sound design back in one at a time.
4. B-roll pass (watched muted, for pace), then text, then the other aspect-ratio versions ("ratios", meaning inferred).
5. Check against the justification test (R-TRL-66) before release.

**S2. Music selection (DOAC method plus outside tools).** Insider: DeDV #70-#71, -IT2 part2 #22.
1. Name the genre (or a mix of two) and its codes (R-SND-01).
2. Search and audition up to 50-60 tracks in that genre; find moments within them and blend emotional tones (R-SND-02).
3. Retime lines to the chosen track (R-SND-18).
4. Outside add-on: the library-panel search method (S3).

**S3. A music-library panel inside Premiere (outside rebuild, mkpt1 @0:10:22-0:11:24).**
1. Open the music library's extension panel next to Effects and Premiere Composer (tabs Music, SFX, Voices, Saved, Studio BETA).
2. Search "by mood, genre, reference track and more", or use "Search by video: find music matching the current frame in timeline". Popular genres shown: Pop, Jazz, Electronic, Hip Hop, Funk, Country, Rock, Classical, RnB, Soul, Disco, Acoustic.
3. Filter, mood = Suspense (his list read "View 2788 tracks").
4. Pick one track; open its three-dot menu: Find similar (to collect alternates for the other sections), Show stems, Like, Add to playlist, Import to timeline at playhead.
5. Trim the picture first, then lay the music, then add SFX last.

**S4. Stretch a hook for tension (DOAC method as described; DeDV #62, #72, @0:52:56-0:58:22).**
1. Hold the footage normal and un-effected through the setup.
2. Use Premiere's generative extend (transcript: "generative stretch out moment") to hold the shot on the guest longer and lengthen the music.
3. Hold a grating string note over the "was that the card" beat.
4. Cut to the close-up of the guest's small smile and stop the music exactly when the card is turned.
5. Retime the spoken lines to the track (R-SND-18); no values are given.

**S5. Voice chain (outside rebuild; 3v4N @0:01:27-0:02:07). DOAC's own chain is unknown.**
1. File, Export, Media File; export the dialogue as an audio-only file (the dialog shows H.264, VBR 1 pass, 19 Mbps, AAC 320 kbps, 48 kHz stereo; whether video is off is unresolved).
2. podcast.adobe.com, Enhance Speech: Speech 90%, Background 10% on the slider (the saved file name reads `..esv2-90p-bg-15p`, so 15% was the saved value). Download.
3. Put the returned file on A1 and mute or replace the original.
4. "Add a bunch of decibels" (amount not shown), then effects in this order: Hard Limiter (Peak, Maximum Amplitude -0.1 dB, Input Boost 0.0 dB, Look-Ahead 7 ms, Release 100 ms, Link Channels on); Parametric Equalizer with a "Vocal Enhancer" preset (band values not visible); Bass, Boost 2.0 dB ("a bit more masculine").
5. Our measurement suggests a ceiling nearer -1 dBTP (R-SND-39).

**S6. SFX level and opener stack (outside rebuild).**
1. Right-click the SFX clip, Audio Gain, Adjust Gain by a negative value (4tpm @0:15:00, about -5 or -10 dB, garbled); judge by ear against the dialogue.
2. Music clip gain demo: Adjust Gain by -25 dB (4tpm); source peak -0.3 dB.
3. 3v4N opener: clap SFX at frame 0 and a piano note a little later; the clap clip shows Peak Amplitude -1.5 dB (source peak; the typed gain is unreadable).
4. 3v4N counter: three camera-shutter clicks on A3-A5, staggered, one per digit (source peak -2.5 dB).

**S7. Music transitions (outside rebuild; mkpt1 @0:11:24-0:14:22).**
1. Song one (slow build) on one track, song two (higher energy) on the next with a gap and a long fade-in; a high string on a third track across the join.
2. Line the beat drop of song two up with the first life-lesson line.
3. For an energy jump: fade out song one, riser into an impact, start the higher-intensity song on the impact, then a breath and a punch-in before the value line.
4. For a joke: remove all music for the funny line, then fade the earlier music back in.

**S8. Guest-intro voice-over (outside rebuild, mkpt1 @0:14:22-0:15:20; insider variant -IT2 #40-#41).**
1. Give Claude the guest's link; ask for a DOAC-style intro (hook, stakes, credibility, teaser); check every fact.
2. Paste into ElevenLabs, choose a voice, download, drop into Premiere. Insider variant: run several voices and stitch the most natural bits.

**S9. Sound map of a 2025-26 opening (derived from the eight measurements; audio inferred).**
1. 0 s: guest on frame 1; bed from the start, or a dry confession hook (R-SND-06).
2. Name pivot (11-24 s for a claim hook, 36-41 s for a value hook, R-TRL-17, R-TRL-18): 0.2-2.7 s of near silence, then the hit (R-SND-07).
3. Body: a bed with speech at -15 to -21 dBFS windows; no total silence (R-SND-15).
4. Last 2-9 s: thin to -30 to -46 dBFS; optional riser (R-SND-16).
5. Last frame: black for 3-5 s with a sub-bass hit, first window about -15 to -20 dBFS, tail under -40 dBFS in 1.5-3 s (R-SND-09, R-SND-10).
6. Host audio within 0.3 s of the black ending (R-SND-11).

**S10. Check the export (derived; the project's own measuring method, not a DOAC step).** `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` for integrated LUFS, LRA and true peak; compare with the table above (-15 LUFS, LRA 4-7, true peak at or below -0.5 dBTP for 2025-26).

## Decision tables

Hook sound by hook type

| hook | sound plan | rules |
|---|---|---|
| Quiet confession or exclusive (Tomlinson) | dry hook, true gaps, near silence at 19.8-20.9 s, bed and bass hit at the name card | R-SND-06, R-SND-07 |
| Thesis or claim (McConaughey, Greene) | continuous bed or dense speech; dropout 0.2 s then hit on the ident | R-SND-07 |
| Value moment or demo (Hart, Pearlman) | name at 36-41 s, so no early pivot; a hit at the name card cannot be read from Hart's levels; Pearlman pulls the mix to -31/-42 dBFS during the reveal | R-SND-17 |
| Chronological news interview (Zelenskyy) | 2.9-5.6 s steady -20 to -28 dBFS under an archive montage, near silence (-50 to -59) before the orange flash cut at 23.7 | R-SND-07 |
| Genre flip (insider) | calm music, trigger word, hard switch, small zoom, focus pull | R-SND-20 |

Ending sound by cut point

| cut | sound | rules |
|---|---|---|
| Mid-clause (Greene) | no thin passage, boom at 89.0 | R-SND-09 |
| After a host question, guest listening (Hart, Zelenskyy, McConaughey) | thin to room tone, optional riser, boom or silence plus card hit | R-SND-08, R-SND-12, R-SND-16 |
| After a host invitation (Tomlinson) | quietest passage 105-114 s, boom at 114.5 | R-SND-08, R-SND-09 |
| Finished statement or short black (2022; Pearlman) | tail decay only | R-SND-13 |

Where the level sits, by era

| era | integrated LUFS | boom | black |
|---|---|---|---|
| 2022 (Adesanya, Grover) | -14.1, -17.5 | none (tail only) | 1.5 s |
| 2024 (Greene) | -17.0 | yes, 3 s decay | 3.04 s |
| 2025-26 (Hart, McConaughey, Tomlinson, Zelenskyy) | -15.0 to -15.9 (Tomlinson -23.5) | yes in three, card hit in Zelenskyy | 3.2-5.17 s |
| 2025-10 (Pearlman) | -14.8 | none | 1.4 s |

SFX pick

| need | use | rule |
|---|---|---|
| mark an ident or the end | low-frequency hit or boom, level about -15 to -20 dBFS first window | R-SND-07, R-SND-09 |
| tension before a hit | riser of about 2.5 s | R-SND-16 |
| a counter digit | camera-shutter click (outside rebuild only) | R-SND-35 |
| a flash or whip cut | nothing proven; if added, keep it under the speech | R-SND-36 |
| sound tied to a topic | a topic SFX pulled down by about 5 or 10 dB on import (outside; sign unverified), then set by ear under the dialogue | R-SND-33, R-SND-34 |

## Do not

- Do not run one song under the whole trailer without changes of tone when the story repeats problem-cost-solution (4xBk c09.3; mkpt1 @0:11:24, outside).
- Do not let the music end abruptly or at random (4tpm @0:06:57, outside).
- Do not leave downloaded SFX at full volume (4tpm @0:15:00).
- Do not rely on one AI voice (-IT2 part2 #41).
- Do not use fast percussive text over a slow, emotional moment (-IT2 part2 #28).
- Do not put a bed under the interview body of a full episode (McConaughey measurement, R-SND-42).
- Do not treat the OZv9 "cinematic violin, 100+ BPM" rule as DOAC's (R-SND-05).
- Do not quote the -1.5 and -2.5 dB "Peak Amplitude" values as gain settings (this chapter's correction).
- Do not leave swear words uncensored in captions; asterisk them (DeDV #59 @0:50:48; R-CAP-41).

## Open questions and gaps

- Listening: no one has heard any opening. A listening pass on the eight openings would settle genre, bed presence under speech, whether the boom is music or a designed hit, and the Pearlman and Zelenskyy endings.
- Caption word-pops, whooshes at flashes and whips, and the subscribe-click sound are asserted by the brief but measured nowhere. Adesanya's VO ask ends at -11 dBFS (7.7-7.9 s) and the click animation (0.9-3.5 s) is visual; its sound is not isolated.
- Dialogue-to-music balance: indistinguishable from levels. Only Tomlinson shows a bed (floor -52/-55 before, -34 after 21.16, speech -22 to -29 sustained, so a bed roughly 5-12 dB under speech is inferred).
- Tomlinson's -23.5 LUFS: upload mix or era is unknown; one more 2025-26 opening and its source file would settle it.
- Host message level against trailer level is inconsistent (R-SND-40); needs the same windows on all clips.
- One full episode only (McConaughey). A second would test the dry body and the closing bed.
- The insider's 15-point checklist (DeDV @0:42:39) is not listed anywhere; audio items may be on it.
- The 4xBk Grover trailer (tears, drop to silence) may or may not be the measured Grover cut.

## Reference frames (look these up yourself)

Public video ids and times of the real DOAC frames behind the rules above. No images ship with this repository: open the video at the time shown.

| source (episode-videoid) | time | what it shows | rules |
|---|---|---|---|
| hart-5sCGZAcXKWg | 134, 136, 139, 148 s | guest listening shot, the black card, the host after it | R-SND-08, R-SND-09, R-SND-11 |
| mcconaughey-QMzxNfX-uAg | 112.4 s | the hard cut to black where the -11.7 dBFS hit is measured | R-SND-09 |
| mcconaughey-QMzxNfX-uAg | 111.0 s | the thin passage (-41 to -46 dBFS) under the desaturating guest | R-SND-08 |
| zelenskyy-5x9dkYIRb58 | 121.0 s | black while the level falls toward digital silence | R-SND-12 |
| zelenskyy-5x9dkYIRb58 | 125.0 s | the DOAC card that follows the hit at 124.0 | R-SND-12 |
| tomlinson-lylGyddTiGg | 21.3 s (first tile) | name card on a white-out where the bed starts | R-SND-07 |
| grover-PjSFlFqxyGc | 40.50-40.94 s | the light leak that lands after the near-silent gap | R-SND-07 |
| adesanya-br5jH40svQ4 | 44.3-45.4 s | a black beat with audio continuing and a peak | R-SND-14 |
| greene-yrwSOMFZvHY | 92.6-149 s | host to camera right after the boom and black | R-SND-11 |
| full | rebuild 0:01:55 | Hard Limiter dialog: Peak, -0.1 dB, boost 0.0, 7 ms, 100 ms | R-SND-39, Recipe S5 |
| full | rebuild 0:02:07 | Hard Limiter, Parametric Equalizer and Bass 2.0 dB stacked | Recipe S5 |
| full | rebuild 0:02:35 | Audio Gain dialog: Peak Amplitude -1.5 dB is the source peak | R-SND-35 correction |
| full | rebuild 0:05:41 | Audio Gain dialog, Peak Amplitude -2.5 dB, shutter clicks on A3-A5 | R-SND-35 correction |
| full | 0:07:09 | Adjust Gain by -25 dB typed on the music clip | Recipe S6 |
| full | 0:10:40 | A music-library panel in Premiere with genres and "Search by video" | R-SND-03, Recipe S3 |
| full | 0:09:50 | A2/A3 music and high-string clips with fade handles | R-SND-29 |
| full-mcconaughey | 7555 s | closing guest shot over the bed measured at -18 to -34 dB | R-SND-43 |
| full-mcconaughey | 7565 s | fade to black before the end card, where the bed lifts to -11/-14 dB | R-SND-43 |
