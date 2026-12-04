---
title: "00. Start here: what this playbook is and how to use it"
summary: "Front matter for the DOAC editing playbook: scope, audience, how to read rule ids and tiers, the one authoritative trailer numbers table, the evidence legend, the two eras, the episode package and the pipeline at a glance."
status: "working draft, unofficial independent study"
evidence: "Mix of A (measured on DOAC footage), B (single insider witness or one episode measured) and C (craft defaults, clearly marked). Each row carries its own tier."
---

# 00. Start here

> Unofficial. This is an independent study of the Diary of a CEO (DOAC) editing style. It is not made, endorsed or checked by DOAC or anyone who works there. Where a number comes from DOAC footage it says so; where it is a craft default it says so.

## What this document is

A step-by-step standard operating procedure for cutting a Diary of a CEO (DOAC) style episode package, from raw footage to delivery. It turns the rule chapters in [`reference/`](../reference/) into a workflow. The evidence behind it:

- eight DOAC trailer openings measured frame by frame (2022-03 to 2026-10),
- one full episode measured (McConaughey, 2025-09, 126 min),
- two Clips-channel clips and two vertical shorts,
- YouTube metadata (titles, descriptions, chapters, thumbnails) for eight episodes,
- the insider, DOAC's trailer lead, as one insider witness across four interviews (2024-09, 2026-08, 2026-10),
- outside tutorials and analysts, who are never DOAC practice and are labelled as such.

It is built from ten sources plus measurements of real DOAC footage. See the evidence legend below and [18 Glossary and sources](18-glossary-and-sources.md) for who each source is.

## Who it is for

An editor who knows Premiere Pro or DaVinci Resolve basics and nothing about DOAC. Steps say what to make and with what numbers. They do not give menu paths, except where a source shows one.

## How to use it

1. Read [01 Format overview](01-format-overview.md) once. Then choose the era (table below) and write it at the top of the project notes.
2. For a trailer, work [03 Inputs and ingest](03-inputs-and-ingest.md), [04 Pre-edit story work](04-pre-edit-story-work.md) and [05 The cold-open trailer](05-cold-open-trailer.md) in order. Chapter 05 is the core of the playbook.
3. Tick the "Checks before you move on" box at the end of each chapter before starting the next.
4. Every number carries a tier in brackets, for example [A], and a rule id, for example (R-TRL-01). Look the id up in the rule reference whose topic matches the prefix: TRL = trailer structure; STO, CLP, PKG, QA = story and packaging; FMT, ROL, ING, EPI, DEL = format and workflow; CUT, BRL = cutting and B-roll; CAP = captions and type; GFX = graphics and transitions; SND = sound and music; LOOK = colour and look; TOOL = tool settings. Rule ids are listed one per row in the ledgers in [`reference/`](../reference/) and indexed, one line each, in [`reference/RULE-INDEX.md`](../reference/RULE-INDEX.md) (generated; never edit it by hand). Chapter 18 holds the glossary and the source index, not the rule index.
5. A tier [C] step is a craft default, not DOAC evidence. Replace it with your house standard if you have one.
6. Where a source says a rule is an outside rebuild (not DOAC's own method), the step says "OUTSIDE REBUILD".
7. No DOAC images ship with this playbook. Each chapter has a **Reference frames** section instead of screenshots. Each line gives the source video id (or episode code), the time, what the frame shows and the rule ids it supports. To look a frame up yourself, open the public video with that id on YouTube and go to that time. Frame times that say "tile labels" are labelled times from a contact sheet: true time is the label plus 15 s.
8. Recipe ids (Recipe A, B, C for the trailer, numbered recipes for story and cutting, T and S recipes for tools) are worked procedures. They live in [`playbooks/`](../playbooks/) and [17 Tool recipes](17-tool-recipes.md).

## What you can reuse

Short version; [`LICENSE`](../LICENSE) is the authority and lists every folder.

| you want to reuse | licence | what you must do |
|---|---|---|
| scripts, QA tools, components, `process/` scripts and schemas, `design/tokens.json`, examples (everything that runs) | MIT | keep the copyright and permission notice |
| the text: `docs/`, `reference/` (including `rules.json`), `playbooks/`, `skills/`, `agents/`, `design/DESIGN.md`, `research/`, `process/AGENTIC-PROCESS.md`, the root `*.md` files | CC BY 4.0 | give credit to this repository, link the licence, say if you changed it |
| DOAC frames, clips, audio, thumbnails, fonts | not included and not licensed here | nothing ships; look the public video up by id and time; clear your own rights |

Credit line you can paste: "Based on the DOAC Editing Playbook, an unofficial independent study, CC BY 4.0." Using the style does not make your work a DOAC product; use your own brand name ([DISCLAIMER](../DISCLAIMER.md)).

## Table of contents

### Chapters (`docs/`)

| chapter | one line |
|---|---|
| [01 Format overview](01-format-overview.md) | What DOAC optimises for, the three products, the era choice |
| [02 Roles, workflow, turnaround, review chain](02-roles-workflow.md) | Who owns what, pass order, pace, who says yes |
| [03 Inputs and ingest](03-inputs-and-ingest.md) | Frame rate, coverage positions, transcript, selects |
| [04 Pre-edit story work](04-pre-edit-story-work.md) | Thesis, hook candidates, value moment, final loop, story sheet |
| [05 The cold-open trailer](05-cold-open-trailer.md) | The 36-step trailer build with measured beat maps |
| [06 Cutting grammar](06-cutting-grammar.md) | Pace, angle choice, reactions, J and L overlap, punch-ins, silences |
| [07 Captions and typography](07-captions-typography.md) | Caption styles, emphasis words, type rules |
| [08 Graphics](08-graphics.md) | Cards, idents, transitions, effects |
| [09 B-roll, stills and archive](09-broll-stills-archive.md) | Cutaways, photo cards, archive treatment |
| [10 Sound](10-sound.md) | Music, sound design, the ending hit, loudness |
| [11 Colour and look](11-colour-and-look.md) | Grade, letterbox, low-point colour code |
| [12 The full episode edit](12-full-episode.md) | Opening block, body grammar, sponsor reads, end card |
| [13 Clips and shorts](13-clips-and-shorts.md) | Clips-channel clips and vertical shorts |
| [14 Thumbnails, titles and packaging](14-thumbnails-titles-packaging.md) | Thumbnail, title, description, chapters |
| [15 Export and delivery](15-export-delivery.md) | Masters, dubs, release package |
| [16 QA checklist](16-qa-checklist.md) | Go or no-go checklist and the common mistakes |
| [17 Tool recipes](17-tool-recipes.md) | Settings per step for common editors |
| [18 Glossary and sources](18-glossary-and-sources.md) | Terms and the source index |

### Folders (these sit beside `docs/`)

| folder | one line |
|---|---|
| [`playbooks/`](../playbooks/README.md) | Task-shaped runbooks (trailer, 9:16, clip, short, carousel, captions, B-roll, graphics, sound, colour, QA, export, packaging) that chain the chapters |
| [`examples/`](../examples/README.md) | Worked examples: a fictional episode through every pipeline file |
| [`skills/`](../skills/) | Agent skill files that let an AI assistant follow these procedures step by step |
| [`components/`](../components/README.md) | Reusable building blocks: caption styles, cards, idents, transitions (28 components; how they work and how to add one) |
| [`design/`](../design/) | Design tokens and specifications (type, colour, spacing) with open-licence fonts only |
| [`qa/`](../qa/) | Scripts and checklists that test a cut against the measured ranges |
| [`process/`](../process/) | Working process: briefs, review rounds, hand-offs |

## Trailer quick path (the one authoritative numbers table)

When a number below differs from the same number elsewhere in this playbook, this table wins. Work order for a trailer: ch. 01, ch. 02 (read once), ch. 03, ch. 04, then ch. 05 steps 1-24 (dialogue foundation, locked), then the passes in this order: ch. 10 music and sound design, ch. 09 B-roll, ch. 07 captions, ch. 08 graphics, ch. 11 look; then ch. 05 steps 26-32 (ending) and 33-36 (lock; step 25 is the pass order you just followed), ch. 15 export, ch. 16 QA. Ch. 06 (cutting grammar) is read before ch. 05 step 14 and applies to the dialogue foundation.

| item | value (2025-26 current look) | tier |
|---|---|---|
| picture length | 99.6-135.4 s, mean 116 s; count to the last picture frame | A |
| first image | guest in the chair, speaking, in frame 1 (6 of 8 openings); never B-roll, an anchor or an announcer first (7 of 8 start on interview footage) | A |
| hook length | no fixed length; it ends where the ident beat starts (7-41 s, median 22 s) | A |
| guest named | 11-24 s after a claim hook; 36-41 s after a value or demo hook; ident before the long story (why the time depends on hook type: [05](05-cold-open-trailer.md), step 10) | A (times); the reason is B/C |
| cut rate | 5-9 shots per 10 s, median shot 1.0-1.4 s, mean about 1.4 s; slower in the last 30 s (the QA script's fail band is not the same range; see the table below) | A |
| captions | beside the face, key word 2-3x the connectives; none in the 2022 look | A |
| near silence before the name hit | 0.2-2.7 s (defined once, below), then a step of +15 to +25 dB | A (inferred from levels, not heard) |
| ending | open loop; optional 2.75-3.6 s listening hold; hard cut to black; sub-bass hit about -15 dBFS (-11.7 to -22.7 measured) falling below -40 dBFS within 1.5-4 s; black 3-5 s (1.4 s minimum) | A (hit and decay inferred from levels, not heard; loop, hold and black length measured on frames) |
| host message after the black | 11-44 s (R-TRL-59 states 11-27 s, four of five; the 44 s message is R-EPI-01, one episode), or the DOAC ident card then a host question (2026-10) | A |
| loudness | about -15 LUFS integrated (-14.8 to -15.9), LRA 4-8 LU, true peak at or below -0.5 dBTP (delivery ceiling: craft default about -1 dBTP, [15](15-export-delivery.md)) | A (inferred from file levels, not heard) |
| pass order | dialogue, music, sound design, B-roll, text, ratios | B |
| 2025-26 title | "Name: claim! claim!", 86-98 characters | A |

## Targets, measured ranges and QA fail bands

Three different numbers get called "the number" in this playbook. Keep them apart. The **measured range** is what the eight DOAC openings show (a description of a small sample). The **target** is what an editor should aim at (the measured range, rounded, or a craft default where it says so). The **QA fail band** is the line at which `qa/doac_qa.py --mode current` prints FAIL; it is an alarm set around the measured sample, not a target and not a verdict. Read each FAIL as a prompt to look ([16 QA checklist](16-qa-checklist.md)). The script's bands come from `qa/trailer_calibration.json`, which holds the raw-detector readings for all eight openings.

| metric | DOAC measured range | editor's target | `doac_qa.py` hard-fail band (current mode) | why the band differs |
|---|---|---|---|---|
| picture length | 99.6-135.4 s, mean 116.1 (five 2025-26 openings; R-TRL-01) [A]; 89.0 s for the one 2024 opening (R-TRL-03) [B]; 57.5 and 59.7 s in 2022 | plan 100-135 s (1:40-2:15), counted to the last picture frame; never shortened for a longer episode (R-TRL-04) | fail below 95 s or above 140 s (legacy mode 55-62 s) | the band is the measured range with about 5 s of margin each side (no source states the margin; it is the script author's choice, and 2023 was not sampled). The 89 s 2024 trailer falls under it: expected, see the three looks in [01](01-format-overview.md) |
| shots per 10 s | analyst-corrected 5.4-8.8 across the six 2024-26 openings (R-CUT-01) [A]; raw detector 6.55-8.53 for the five trailer-style ones, 2.61 for the Zelenskyy news opening | 5-9, aim near 7 | fail below 5.5 or above 9.5 | the script counts raw detector cuts, not designed shots (R-CUT-35). Raw and analyst counts agree within about 0.3 per 10 s in four of the five trailer-style openings and the raw count reads 1.5 higher in one (Pearlman), so the band is the target moved up by 0.5. At the low end it is stricter than the target (5.5, not 5). A news-style opening fails by design |
| median shot | analyst 1.0-1.4 s (R-CUT-01); raw detector 1.0-1.14 s for the five trailer-style openings [A] | 1.0-1.4 s, mean about 1.4 s | fail below 0.8 s or above 1.4 s | the upper edge is the target's; the lower edge leaves 0.2 s under the fastest measured median (1.0 s) so a faster cut is flagged only when clearly faster |
| integrated loudness | -14.8 to -15.9 LUFS on the 150 s opening files that include the host message (R-SND-37); -15.1 to -16.0 on the trailer picture alone; -13.4 to -18.9 across seven of the eight openings; Tomlinson -24.9 [A, inferred from file levels, not heard] | about -15 LUFS integrated, LRA 4-8 (a trailer-only export lands near -15 to -16) | fail below -19.5 or above -13.0 LUFS | deliberately wide: drawn to hold seven of the eight measured openings, so it catches gross errors (a very quiet or crushed file) and is not a target. Tomlinson is the one measured file outside it |
| true peak | -0.5 to -5.5 on the trailer window of the eight; -0.5 to -2.8 on the 150 s files, plus +0.1 for Adesanya (R-SND-37, R-SND-39) [A] | ledger: at or below about -0.5 dBTP (R-SND-37, A). Craft default [C]: set the limiter ceiling at about -1 dBTP (R-SND-39) | fail above -0.5 | the band is the ledger ceiling; the -1 ceiling leaves 0.5 dB for the lossy encode. See "Peak, true peak and sample peak" below |
| black at the end | 3.04-5.17 s in five of the six 2024-26 openings, Pearlman 1.4, median of the six 3.7 s; the 2022 clips about 1.5 (R-TRL-54) [A] | 3-5 s | fail below 1.4 s (legacy mode: below 1.2 s) | a floor only: it is the shortest black measured (Pearlman). A black of 1.4-3 s passes the script but is under the target, so check this one by eye |
| near silence | 0.2-2.7 s at the name pivot (R-SND-07); 0.8-2.7 s before another hit or section change (R-TRL-39) [A, inferred from levels, not heard] | 0.2-2.7 s at the name pivot, then the hit | no hard band; a soft check (warn only) | see "Near silence, defined once" below: the script can only see that a quiet 0.25 s window exists |

Other hard checks have no separate band: first frame not black (R-TRL-05), and in legacy mode the legacy lengths above. Soft checks (frame rate, audio in the first 0.5 s, last 30 s slower, boom level and decay) only warn.

### Near silence, defined once

*Near silence* is a stretch where the 0.25 s loudness windows sit below about -40 dBFS (the ledger quotes -40 to -55). Three durations are attached to it and they are not the same measurement:

- **0.2-2.7 s at the name or ident pivot**, followed by a hit of +15 to +25 dB (R-SND-07). This is the designed beat in front of the guest's name. Use it as the target.
- **0.8-2.7 s before any hit or section change** (R-TRL-39). The same idea measured over a wider set of events (it includes Grover's 0.8-1.0 s dip), so the shortest example is longer.
- **What the QA script tests:** whether any single 0.25 s window below -40 dBFS exists more than 1 s into the picture and more than 3 s before it ends. It does not measure length and does not check that the window sits at the name or before a hit. Passing it means "a quiet window exists", nothing more.

All three are inferred from level curves of delivered files; nobody has heard the audio.

### Peak, true peak and sample peak

The ledger target (R-SND-37) is a true peak at or below about -0.5 dBTP. The script asks ffmpeg for `ebur128=peak=true` and prints the peak under the unit name ffmpeg uses (dBFS). Its report records which kind it read in `peak_kind`: "true peak" when ffmpeg printed a true-peak block, otherwise "sample peak", which can read up to about 1 dB lower than the true peak. If your report says sample peak, or if you re-encode after the check, measure true peak separately on the final delivered file (for example with `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`, or a true-peak meter) before you treat a pass as proof. Chapter [15](15-export-delivery.md) gives the delivery ceiling.

Terms used before [18](18-glossary-and-sources.md):

- *ident* = the beat where the guest is named and credited (card, voice-over or lower third).
- *frankenbite* = a line built from words taken from different answers.
- *Jenny* = the insider's fictional busy viewer, used as a relevance test (no method is given: ask whether she would keep watching).
- *ratios* = the insider's name for the final pass that makes the aspect-ratio and format versions of the trailer ("Below the Iceberg", step 11: finish the ratios and formats, a digest of the Feb 2026 Not Your Story interview with the same insider). The sizes themselves are not stated. This playbook's standing assumption is a 16:9 master and a 9:16 vertical version from one edit.
- *loop* = a question or promise the trailer opens and does not close.
- *near silence* = defined once in "Near silence, defined once" above.
- *look* = one of the three looks (2022 legacy, 2024 transitional, 2025-26 current) defined in [01](01-format-overview.md).

If you cannot determine something the sources never measured (DOAC's exact fonts, the music genre, the exact boom sound), choose by the class given in the chapter, say so in your delivery notes, and do not claim it as DOAC's.

## Evidence legend

| tier | meaning | how to treat it |
|---|---|---|
| A | Measured on real DOAC footage in two or more clips, or measured on footage and also stated by the insider | Follow it unless you have a reason to leave it |
| B | One opening or one episode measured; or an insider claim (single witness) with consistent measurement; or an outside claim that has some evidence | Follow it, and expect exceptions |
| C | Craft default, reader inference, or an outside claim with no evidence or contradicted by measurement | A starting point only. Marked "craft default" where it fills a gap |

Basis labels used in the notes: **Measured** (frame, level and metadata measurement of DOAC footage), **Insider (single witness)** (the same person in four interviews, so agreement between interviews shows consistency, not independent confirmation), **Outside analysis** and **Outside rebuild** (tutorial makers and analysts who never worked at DOAC), **Reader inference** (our reading of measured data), **Craft default** (a house-standard fill where no source speaks).

Limits that apply everywhere: levels and sound events were inferred from loudness curves of YouTube-delivered copies and never heard; no retention, click-through or A/B data exists in any source; every "why it works" is the insider's or ours.

Two reading rules for the tier column:

- **Tier A on a sound row means "A, inferred from levels, not heard".** The tier says the level pattern was measured in two or more files. It does not say anyone listened. Wherever a chapter writes an audio finding with an A, read it that way (the sound ledger and [10](10-sound.md) repeat the label).
- **Tier A on a font row is about the class, not the family.** "Heavy neo-grotesque for body words", "high-contrast serif for reflective words" and "distressed condensed stencil for friction words" are measured classes. DOAC's actual font families are unknown (R-CAP-17); every family name in this playbook is an open-licence stand-in or a reader's guess.

Small-sample caveats. Eight trailer openings, five of them from 2025-26, one from 2024, two from 2022, none from 2023. "Guest in frame 1" is 6 of 8 and "starts on interview footage" is 7 of 8; with that sample, "almost always" is the honest reading, not "always". Shot rates (5-9 per 10 s) rest on five trailer-style openings plus one news-style opening, counted two ways (raw detector and analyst, R-CUT-35) that can differ by more than 1 per 10 s. Treat each as a description of that sample, not a law.

Frame rate: DOAC's delivered files measured 25 fps (24 fps for one interpreted episode). You may choose any rate. 24, 25 or 30 pass (see [03](03-inputs-and-ingest.md)).

## The two eras

Match one era per package. Do not mix them. 2023 was not sampled. The one 2024 trailer (Greene, 89 s) sits between the two; the three looks, their measured lengths and the matching `doac_qa.py` mode are defined once in [01 Format overview](01-format-overview.md#the-three-looks).

| | 2022 legacy look (n=2: Adesanya, Grover) | 2025-26 current look (n=5; Zelenskyy is a news-interview variant) |
|---|---|---|
| Show bumper | 7.3 s title card with subscribe click, then 0.7 s black [A] (R-TRL-02) | none [A] (R-FMT-02) |
| Trailer length (picture) | 57.5 and 59.7 s [A] | 99.6 to 135.4 s, mean 116.1 [A] (R-TRL-01) |
| Hook | announcer over entrance B-roll, or contrarian claim on the guest's face [A] | guest in the chair, speaking, in frame 1 (6 of 8 openings) [A] (R-TRL-05) |
| Ident | credential cards, 5.5 s (Grover) [A] (R-TRL-20) | name card of 2.7-3.7 s or one voice-over line per claim [A] |
| Captions | none at all [A] (R-CAP-01) | on 60-95% of seconds [A] (R-FMT-10) |
| Ending | finished statement; strobe or cut to black 1.5 s [A] (R-TRL-57) | open loop, sub-bass hit over 3-5 s of black [A] (R-TRL-48, R-TRL-53, R-TRL-54) |
| After the black | host: "So without further ado, I'm [host name] ...", then title card with subscribe click [A] (R-TRL-60) | host to camera, 11-44 s (11-27 s in four of five), subscribe message; 2026-10: DOAC ident card then host question [A] (R-TRL-59) |
| Thumbnail and title | single-claim title, name first or last; neutral chapter titles [A] (R-PKG-11, R-PKG-24) | "Name: claim! claim!", 86-98 characters; chapter titles as quotes and promises [A] |
| Chapters | about 13 (6.5-6.8 min each), plus a final "last guest's question" chapter in 2022-24 [A] (R-PKG-23, R-PKG-27) | 20-35 chapters (3.1-3.6 min), no last-question chapter [A] |
| Master | 1080p top rendition [A] (R-ING-02) | 2160p offered [A] |

## Deliverables of a DOAC-style episode package

1. Trailer (cold open): 99.6-135.4 s of picture in the current look ([05](05-cold-open-trailer.md)).
2. Opening block after the trailer: black card 3-5 s, then host solo message (11-44 s) or the DOAC ident card, then the host's first question ([12](12-full-episode.md)).
3. Full episode edit with an end card of about 9.3 s ([12](12-full-episode.md)).
4. Clips-channel clips, 4:07-5:20 each, with a 9.5 s end card ([13](13-clips-and-shorts.md)).
5. Vertical 9:16 shorts ([13](13-clips-and-shorts.md)).
6. Thumbnail 1280x720, title, description with chapter timestamps, tags, end screen ([14](14-thumbnails-titles-packaging.md)).
7. Platform versions of the trailer (the insider's "ratios" pass; no source gives a platform size, so any size in this repository is a craft default [C]: look up each platform's current spec before you export) (R-DEL-08).
8. Dubbed audio tracks, where they exist ([15](15-export-delivery.md)) [B] (R-DEL-03).

## Pipeline at a glance

Time budgets are stated by one insider for the trailer only. Nothing in any source gives a time for the long-form edit.

| stage | input | output | time budget | role |
|---|---|---|---|---|
| [01 Format overview](01-format-overview.md) | brief, era | era and product chosen | not stated | trailer lead |
| [02 Roles and workflow](02-roles-workflow.md) | schedule, team | roles, pass order, review chain | not stated | trailer lead |
| [03 Inputs and ingest](03-inputs-and-ingest.md) | recording, research sheet, transcript | organised project, selects sequence | not stated | trailer editor |
| [04 Pre-edit story work](04-pre-edit-story-work.md) | transcript, research sheet, thumbnail angle | story sheet (thesis, hook candidates, value, low point, final loop) | inside the 2.5 days per trailer [B] | trailer editor |
| [05 Cold-open trailer](05-cold-open-trailer.md) | story sheet, selects | locked trailer picture | about 2.5 days per trailer, production passes within 2 days [B] (R-ROL-01) | lead and one editor own it end to end; B-roll, text, ratios by two more [B] (R-ROL-02) |
| [06 Cutting grammar](06-cutting-grammar.md) | dialogue foundation | cut rhythm | inside the trailer budget | trailer editor |
| [07 Captions and type](07-captions-typography.md) | locked dialogue | caption pass | inside the trailer budget | text role [B] |
| [08 Graphics and transitions](08-graphics.md) | locked dialogue | cards, idents, effects | inside the trailer budget | text and B-roll roles |
| [09 B-roll](09-broll-stills-archive.md) | locked dialogue | cutaways | inside the trailer budget | B-roll, animation, AI role [B] |
| [10 Sound and music](10-sound.md) | dialogue plus B-roll | music, sound design, hit | inside the trailer budget | lead (chooses music) [B] |
| [11 Colour and look](11-colour-and-look.md) | picture | grade, low-point colour code | not stated | trailer editor |
| [12 Full episode](12-full-episode.md) | recording, trailer | episode with opening block, chapters, sponsor reads, end card | not stated; one news-cycle episode went from recording to publication in 6 days [B] (R-ROL-13) | long-form team (not described by any source) |
| [13 Clips and shorts](13-clips-and-shorts.md) | episode | clips, shorts | not stated | Clips team (separate) [B] (R-CLP-19) |
| [14 Packaging](14-thumbnails-titles-packaging.md) | story sheet, trailer, episode | thumbnail, title, description, chapters | thumbnails arrive about a week ahead for testing [B] (R-ROL-04) | marketing colleague runs variants [B] (R-QA-07) |
| [15 Export and delivery](15-export-delivery.md) | locked episode | master, dubs, release package | not stated | long-form team |
| [16 QA](16-qa-checklist.md) | everything above | go or no-go | review is the spare half day [C] | lead approves [B] (R-ROL-06) |
| [17 Tool recipes](17-tool-recipes.md) | per tool | settings per step | not stated | editor |

## Reference frames

None. This front matter makes no frame-level claim. See the Reference frames section of each chapter.

## Gaps

- The sample is small: eight trailer openings, one full episode, four short-form pieces. Treat every figure as a description of that sample.
- No retention, click-through or A/B data exists in any source.
- DOAC's exact fonts, music genre and boom sound are unknown. Choose by the class given in the chapter.

<!-- nav:start -->
## Navigation: every hub, playbook, skill and agent

Hubs: [Root README](../README.md) | [Skills index](../skills/README.md) | [Playbooks index](../playbooks/README.md) | [Agents index](../agents/README.md) | [Agentic process A to Z](../process/AGENTIC-PROCESS.md)

Playbooks (19): [broll-and-archive](../playbooks/broll-and-archive.md), [captions-and-typography](../playbooks/captions-and-typography.md), [carousels](../playbooks/carousels.md), [clips-16x9](../playbooks/clips-16x9.md), [colour-grading](../playbooks/colour-grading.md), [editing-process](../playbooks/editing-process.md), [episode-16x9](../playbooks/episode-16x9.md), [export-and-delivery](../playbooks/export-and-delivery.md), [graphics-and-components](../playbooks/graphics-and-components.md), [production-process](../playbooks/production-process.md), [qa-and-review](../playbooks/qa-and-review.md), [recipes](../playbooks/recipes.md), [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), [shorts-9x16](../playbooks/shorts-9x16.md), [sound-design-and-style](../playbooks/sound-design-and-style.md), [thumbnails](../playbooks/thumbnails.md), [trailer-16x9](../playbooks/trailer-16x9.md), [trailer-9x16](../playbooks/trailer-9x16.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md)

Skills (17): [doac-broll-archive](../skills/doac-broll-archive/SKILL.md), [doac-captions-typography](../skills/doac-captions-typography/SKILL.md), [doac-carousels](../skills/doac-carousels/SKILL.md), [doac-clips-16x9](../skills/doac-clips-16x9/SKILL.md), [doac-colour-look](../skills/doac-colour-look/SKILL.md), [doac-cutting-and-zooms](../skills/doac-cutting-and-zooms/SKILL.md), [doac-episode-body](../skills/doac-episode-body/SKILL.md), [doac-export-delivery](../skills/doac-export-delivery/SKILL.md), [doac-graphics-components](../skills/doac-graphics-components/SKILL.md), [doac-ingest-and-prep](../skills/doac-ingest-and-prep/SKILL.md), [doac-orchestrator](../skills/doac-orchestrator/SKILL.md), [doac-packaging](../skills/doac-packaging/SKILL.md), [doac-qa](../skills/doac-qa/SKILL.md), [doac-shorts-9x16](../skills/doac-shorts-9x16/SKILL.md), [doac-sound-design](../skills/doac-sound-design/SKILL.md), [doac-story-harvest](../skills/doac-story-harvest/SKILL.md), [doac-trailer-16x9](../skills/doac-trailer-16x9/SKILL.md)

Agents (17): [broll-researcher](../agents/broll-researcher.md), [caption-designer](../agents/caption-designer.md), [carousel-designer](../agents/carousel-designer.md), [colour-advisor](../agents/colour-advisor.md), [completeness-auditor](../agents/completeness-auditor.md), [cut-planner](../agents/cut-planner.md), [evidence-auditor](../agents/evidence-auditor.md), [graphics-designer](../agents/graphics-designer.md), [independent-reviewer](../agents/independent-reviewer.md), [leak-and-licence-auditor](../agents/leak-and-licence-auditor.md), [orchestrator](../agents/orchestrator.md), [packaging-strategist](../agents/packaging-strategist.md), [qa-gate](../agents/qa-gate.md), [shorts-adapter](../agents/shorts-adapter.md), [sound-designer](../agents/sound-designer.md), [story-editor](../agents/story-editor.md), [transcript-analyst](../agents/transcript-analyst.md)

Also: [examples](../examples/README.md), [research](../research/README.md), [fonts](../fonts/README.md), [design system](../design/DESIGN.md), [example coverage table](../process/examples/COVERAGE.md), [components](../components/registry.json), [QA scripts](../qa/doac_qa.py), [tools](../tools/measure.py)
<!-- nav:end -->
