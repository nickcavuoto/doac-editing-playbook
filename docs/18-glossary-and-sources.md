---
title: "18. Glossary and source index"
summary: "Definitions of every term of art, the evidence tiers and basis labels, an index of every source (with public YouTube ids, who, what kind of witness and how far to trust it), the corrections that change how the evidence reads, and the open gaps for contributors to close."
status: "Unofficial independent study. Reference chapter. Updated whenever a source is added or a correction is found."
evidence tier mix: "Reference only. It defines tiers A, B and C and labels every source; it adds no new rules."
---

# 18. Glossary and source index

This is an unofficial, independent study of the Diary of a CEO (DOAC) format. It is not affiliated with or endorsed by DOAC or anyone who works there. No DOAC screenshots ship with this repository; where a chapter cites a frame, it gives the public video id and a time so you can look it up yourself. Chapter links: [05 cold-open trailer](05-cold-open-trailer.md), [06 cutting grammar](06-cutting-grammar.md), [07 captions and typography](07-captions-typography.md), [08 graphics](08-graphics.md), [09 B-roll, stills, archive](09-broll-stills-archive.md), [10 sound](10-sound.md), [11 colour and look](11-colour-and-look.md), [12 full episode](12-full-episode.md), [13 clips and shorts](13-clips-and-shorts.md), [14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md), [15 export and delivery](15-export-delivery.md), [16 QA checklist](16-qa-checklist.md), [17 tool recipes](17-tool-recipes.md).

## Goal
Define the terms, say who every source is and how far to trust them, list the corrections that change how the evidence reads, and collect the open gaps for contributors to close.

## Time budget
Not applicable.

## Evidence
Reference section. Every statement about a source comes from the study's reading of that source and the corrections listed below.

## Inputs
- The nine reference chapters of the research (trailer structure, story and packaging, format and workflow, cutting and B-roll, captions and type, graphics and transitions, sound and music, look and recipes) and the corrections listed in this chapter.
- The list of reference frames (video id, time, what it shows, rule ids), which this repository publishes as tables at the end of each chapter instead of images.

## Steps
1. **Read the evidence tiers before you quote any number.**
   - **A** = measured on real DOAC footage in 2 or more files, or measured and matched by the insider's statement.
   - **B** = one file (a single opening, the single full episode, one clip), or one insider statement, or an outside analyst with evidence.
   - **C** = craft default, reader inference, or an outside claim without evidence. Not DOAC evidence.
   - **Basis labels** on rules: Measured; Insider (single witness); Outside analysis (a tutorial maker's reading); Outside rebuild (their own settings); Reader inference; Craft default.
2. **Use the glossary below** when a rule or recipe uses a term of art.
3. **Check the source index** before leaning on a claim: a tutorial maker's rule is not DOAC practice, and the insider's claims count once, however many interviews repeat them.
4. **Apply the corrections** (list below) whenever you read a source transcript, because auto-generated transcripts can carry the wrong names.
5. **Close the gaps** (collected list below) in the order that moves the most rules from [B] to [A].

### Glossary
| Term | Meaning in this playbook |
|---|---|
| Trailer, cold open | The 99.6-135.4 s (2025-26) or 57-60 s (2022) opening cut that makes a viewer commit to the episode. Not a recap. |
| Hook | The first words and image of the trailer: guest in the chair, speaking, with the claim on screen. |
| Ident | The moment the guest's name is delivered (card, voice-over or host), 11-41 s in depending on the hook type. |
| Moment of value | One free tip, framework, named concept or quotable line a viewer could keep. |
| Open loop, unpaid promise | A promise the trailer plants and does not answer; the last one ends the trailer (mid-clause, held host question or host invitation). |
| Black card | The 3-5 s black after the trailer's last picture (1.4 s minimum). |
| Boom | The sub-bass hit on the cut to black, low-frequency only, decaying in 1.5-4 s. Inferred from levels. |
| Host message | The 11-44 s host-to-camera piece after the black (2024-25), darker and warmer than the interview. |
| DOAC ident card | The 2026 brand card after the black: empty studio, glowing "DOAC", "A FLIGHTSTORY SHOW". |
| Bumper | The 7.3 s 2022-only title card with subscribe click that opened trailers. |
| Pod cut, de-fluffed pod cut | A roughly 1-hour cut of a 2-hour recording with fluff removed. Used for trailer selects only, never as the long-form edit. |
| Zoom-in | The insider's word for one focused review pass of one layer. Not a camera move. |
| "Ratios" | A final pass in the insider's pipeline, never defined (probably aspect or platform versions). Write no value. |
| Three hats | Story (top hat), marketing (baseball cap), data (hard hat). Wear one at a time; the story hat decides. |
| "Jenny" test | Ask what a fictional ordinary viewer gains from the hook; if only the guest's fame, rebuild. |
| 15-point checklist | The insider's internal trailer gate. Only six items are known ([16 QA checklist](16-qa-checklist.md)). |
| Chapter start on the host's question | The episode body rule: each chapter begins when the host asks; no card. |
| Community Notes banner, roadmap bar | One-off notices on the host's first question in one episode ([12 full episode](12-full-episode.md)). |
| Progress bar, logo sting, typed-URL CTA | The three parts of the sponsor-read machinery ([12 full episode](12-full-episode.md), step 15). |
| End card | The static 9.3 s card at the end of an episode ([12 full episode](12-full-episode.md)), or the 9.5 s Clips card ([13 clips and shorts](13-clips-and-shorts.md)). |
| Address family, quote family | The two thumbnail voices: Title Case second person, or lowercase guest quote ([14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md)). |
| Clips channel, Short | The 16:9 4-5.5 min clip channel; the vertical 9:16 products ([13 clips and shorts](13-clips-and-shorts.md)). |
| LUFS, LU, LRA, dBTP | Integrated loudness; loudness difference; loudness range; true-peak level. |
| J cut, L cut | Audio leads or trails its picture across a cut. |
| Punch-in | A tight crop on one word, 0.5-0.7 s in DOAC trailers. |
| Era | 2022 legacy (bumper, 57-60 s trailer, finished ending), 2024-25 (no bumper, open loop, black, host message), 2026 (ident card, restrained black-void documentary variant). The trailer "looks" (2022 legacy, 2024 transitional, 2025-26 current) and their `qa/doac_qa.py` modes are defined once in [01 Format overview](01-format-overview.md#the-three-looks). |
| Near silence | A stretch of 0.25 s windows below about -40 dBFS; 0.2-2.7 s at the name pivot (R-SND-07), 0.8-2.7 s before another hit (R-TRL-39). Defined once in [00 Start here](00-start-here.md#near-silence-defined-once). |
| Episode codes | ADE Adesanya (2022-03), GRO Grover (2022-05), GRE Greene (2024-03), MCC McConaughey (2025-09), TOM Tomlinson (2025-10), PEA Pearlman (2025-10), HAR Hart (2025-11), ZEL Zelenskyy (2026-10). |

### Source index
Short codes (first column) are used in the chapters where a source is cited. Video ids are public YouTube ids.

| Id | Who | Kind of witness | Era | How far to trust it |
|---|---|---|---|---|
| 4xBkm13C3iU (4xBk) | Host and channel owner (not DOAC) interviews **the insider**, introduced as the creative lead behind the viral trailers | Insider (single witness), first-hand, audio only, 1:21:18 | Recorded 2024-09 (posted 2024-09-24) | High for workflow, team, story logic. No fonts, sizes, hex, LUFS or plug-ins. Auto-transcripts can label the guest with the host's first name: read those lines as the insider. |
| RRgItmGFrG0 (RRgI) | Clip from the same host's channel; on-screen lower third names **the insider**, Director of Trailers at DOAC (one note records the word "Former"; unresolved) | Insider (single witness), 9:24 | Posted 2026-10-25 | High for the 4-part trailer formula, cadence and order of passes. Repeats the same witness. |
| DeDVIaD3Zvk (DeDV) | Host (a second channel owner, not DOAC) interviews the DOAC trailer lead; the guest is not named in the transcript, probably the same insider (not verified) | Insider (probable single witness), audio only, 1:30:01. Includes the host's own claims and ads, labelled separately | Posted 2026-08-01 | High for trailer craft; none for long-form, thumbnails (rated, not made), colour, export. |
| -IT2_TYF8X8, parts 1 and 2 (IT2) | Host (The Passionate Few Podcast; never worked at DOAC) interviews guest **the insider**, DOAC trailer editor | Insider (single witness), audio only, 2:38:29 | 2026-08 | High for team, culture, tools, AI use, checklist hints. The host's gender-psychology and count claims are his own. |
| OZv9OC7973U (OZv9) | Editing Explained: the founder of The Editing School, live class | Outside analysis, 1:37:13, audio only. Not DOAC; admits he is inferring | Not recorded | His numbers (length bands, statement counts, 30%/80% pattern interrupts) are his own rules, not DOAC's, and the eight trailers contradict them (R-QA-18). Tier B at best. |
| mkptFpHmneg (mkpt, with parts mkpt1 and mkpt2) | Maciej Dziuba | Outside rebuild, 48:48. Not DOAC. First half: whiteboard with pasted DOAC stills plus his rebuild; second half his own self-podcast project with no DOAC footage. DOAC knowledge is second-hand from the the insider interview | 2026 | Frames of real DOAC stills are evidence; every value is his own build; the "2026 breakdown" is the presenter's own rebuild. |
| 3v4N4BwNnvk (3v4N) | Oskar's Editing Lab (Oskar, freelance editor) | Outside rebuild, 9:19: a click-by-click rebuild of the first 20 s of a DOAC clip | 2026-01-13 | Exact values, but his settings. AutoCut and Hera plugs are partly commercial. |
| ts6zbsfWCps (ts6z) | Podcast Support | Outside analysis, 7:45: the "5 Ps" psychology framework with a few DOAC clips | 2025-12-03 | Opinion (B/C). Only the DOAC clips shown are evidence. |
| kywQpWAPXZg (kywQ) | Two agency presenters (names not verified) | Outside analysis, 9:43: one DOAC intro (Vitamin D episode) broken into 5 beats. Attributes the list to the insider, which nothing in the video shows | Date not recorded | The frames are real; the interpretation is theirs. Hearsay on the origin. |
| 4tpm7mgeChU (4tpm) | An unnamed YouTube producer (sells a preset pack) | Outside rebuild, 17:02: a 5-phase trailer system in her real Premiere project | Date not recorded | Click recipes are exact for her project; not DOAC's; includes a sales plug. |
| Eight DOAC trailer openings (ADE, GRO, GRE, MCC, TOM, PEA, HAR, ZEL) | Real DOAC footage (YouTube re-encodes, 720p stills) | **Measured**; ids br5jH40svQ4 (ADE), PjSFlFqxyGc (GRO), yrwSOMFZvHY (GRE), QMzxNfX-uAg (MCC), lylGyddTiGg (TOM), 4qfxHfBJ3Mw (PEA), 5sCGZAcXKWg (HAR), 5x9dkYIRb58 (ZEL) | 2022-03 to 2026-10 | The strongest evidence. Hex values are estimates from compressed frames; audio is read from levels, not heard; no 2023 opening. |
| Full episode (McConaughey, QMzxNfX-uAg) | Real DOAC footage, 126 min, 360p copy | Measured, one episode; no transcript; not listened to | 2025-09 | Tier B for everything it alone shows ([12 full episode](12-full-episode.md)). |
| Clips and shorts | Two Clips-channel clips (Adesanya, Grover) and two vertical shorts | Measured, n=2 and n=2 | 2022-23 clips; shorts from the same week, one not identified as DOAC footage | Thin ([13 clips and shorts](13-clips-and-shorts.md)). |
| Thumbnails, titles, descriptions, chapters | Metadata and 8 thumbnails | Measured on all 8 episodes | 2022-26 | Strong ([14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md)). No performance data. |

the insider, DOAC's trailer lead, is a public interviewee and the single insider witness behind every "Insider" label in this playbook.

### Corrections that matter
- **the insider is ONE insider across four sources** (4xBk, RRgI, DeDV probably, IT2). Agreement among them is consistency, not independent confirmation. His claims are labelled Insider (single witness); tier A needs measurement or a second kind of evidence.
- **The hosts never worked at DOAC**: The channel owners and hosts interviewed the insider. Where a transcript of 4xBk attributes a DOAC claim to the host's first name, it is the insider, the guest.
- **The 2026 breakdown (mkpt) is the presenter's own rebuild**, with no DOAC footage in its second half. OZv9, 3v4N, ts6z, kywQ and 4tpm are not DOAC sources; the DOAC clips they show are the real evidence.
- Where the insider conflicts with a tutorial maker (for example "10-15 s hook" against his own 20 s, 41 s and 2:17 examples), this playbook states both and prefers the insider unless a measurement says otherwise. Era matters: 4xBk is 2024-09, DeDV 2026-08, RRgI 2026-10.
- **Contact-sheet timestamps run early**: a tile labelled T shows the frame at about T + 2.5 s on the 5 s tutorial sheets and T + 15 s on the 30 s full-episode sheets. Frames pulled with `ffmpeg -ss T`, shot sheets of the openings and transcript times are exact. Pull a frame before quoting a time.
- Do not repeat "400 trailers", "15 million subscribers" or "100 thumbnails per video" as DOAC facts; they are host claims or unverified.
- The insider's "90 seconds" is the 2024 figure; 2025-26 trailers run 1:40-2:15.

### Gaps for contributors to close
Collected from all chapters; the first two groups promote the most rules.

*More footage and measurement*
1. A second full episode, ideally one 2024 file and one 2026 file, plus a transcript and a 1080p or 4K source: would promote chapter-start, no-graphics body, sponsor machinery, closing shot, end card and photo cards to [A], and show whether the host message, banner and roadmap recur ([12 full episode](12-full-episode.md)).
2. Openings from 2023 to date the format change (bumper gone, captions begun, 2022 finished ending against the open loop).
3. A sample of full episodes for ad placement (PEA and TOM "Ads" chapters at 37-70% and 46-88% of runtime against McConaughey at 55% and 75%).
4. Frames and checks for the insider-only devices: the crash zoom, Dutch angle plus focus pull, virtual pan, the 7-Kevins slice, the outfit gag; and an AI-footage check of the named trailers.
5. A 4K download plus waveform and vectorscope for the real grade; a colour-picker pass on the best-quality files; a font-identifier pass on 1080p stills.
6. 25 fps consecutive frames for speed ramps and slow motion; a background-parallax check for punch-in versus second camera; a waveform-against-frame pass on the six 2024-26 openings for J and L cut lead and lag.
7. A second 2026 clip to see whether Zelenskyy's blur-default captions and DOAC ident card are a house style; more 2024-25 host messages to see whether the progress bar returns and whether light leaks or strobes appear after 2024-03; a pull of the McConaughey frames around 23.4-23.7 s to settle when the name ident first appears on the host (about 23.68 s measured against an earlier 23.48 s).
8. A dated thumbnail capture or Test and Compare history; a wider Clips sample after 2023; vertical trailers.

*Listening*
9. A listening pass on the openings, host messages, sponsor reads and closing bed: is the boom music or a designed hit, whether there is a bed under speech, whether caption pops, whooshes or the subscribe click have sound, and the true Pearlman and Zelenskyy endings.
10. Tomlinson's -23.5 LUFS: upload mix or era; the host-message level against the trailer level across all clips.

*From the insider or DOAC*
11. The nine unknown items of the 15-point checklist; what "we merge the hook within the main body now" means; which version of a trailer the insider means when he describes his Grover and Adesanya examples (they may not be the clips measured here); whether the 2022 finished ending reflects an earlier framework or only an era; and whether the "last guest's question" ritual ended after 2024.
12. The meaning of "ratios" and any specs for platform versions.
13. DOAC's own plug-ins and presets; master codec, bitrate, loudness target, true-peak ceiling and export presets; camera package, sync, proxies, naming, project frame rate and colour space.
14. How the long-form team is organised and how long the long-form edit takes; how Clips are chosen and by whom.
15. How DOAC clears TV archive, stage footage and social posts, and whether it removes watermarks.
16. Why the first-question notice is a banner in one episode and a player card in another.

*Performance data*
17. Retention, click-through, impressions and A/B results for any hook length, caption style, thumbnail or title: every "why" in the chapters is the insider's reasoning or ours [C].
18. A full publishing schedule: the Monday or Thursday 08:00 UK pattern is a sample of 8 uploads, not a complete schedule (R-PKG-28).

## Decision points
- Source says "DOAC does X" and is an outside tutorial: treat it as [B] or [C]; look for a measurement.
- Source is the insider: label it Insider (single witness), even if three of his interviews agree.
- A transcript shows the host's first name next to a DOAC claim in 4xBk: replace it with the insider.
- A number comes from a contact-sheet tile: pull the frame at the stated time before using it.
- Rule disagrees between an outsider and a measurement: the measurement wins (for example R-QA-18).

## Checks before you move on
- [ ] Every number you rely on has a tier and a rule id.
- [ ] No outside rebuild value is passed on as DOAC's.
- [ ] No claim uses the insider as if he were four independent witnesses.
- [ ] You know which era your episode matches before copying a pattern.

## Common mistakes
- Treating the 2026 mkpt breakdown or any tutorial as DOAC evidence.
- Reading the insider's agreement across four interviews as confirmation.
- Taking a contact-sheet time at face value.
- Using the 2022 patterns on a 2025-26 episode, or the reverse.

## Reference frames
None for this chapter. Each chapter ends with its own table of reference frames (public video id, time, what it shows, rule ids). No images ship with this repository.

## Gaps
- Not every source's date is recorded (OZv9, kywQ, 4tpm).
- The identity of the DeDV interviewee is likely but not verified.
- The RRgI lower-third wording ("Director" or "Former Director") is unresolved between two readings of the same lower third.
- See the collected list above for the evidence gaps.
