---
title: "Playbook: the 16:9 cold-open trailer, start to finish"
summary: "A newcomer's runbook for cutting a 99.6-135.4 s Diary of a CEO (DOAC) style trailer from raw footage and a transcript to a locked, measured, delivered 16:9 master, in the correct pass order, with every measured number and rule id."
status: "working draft, unofficial independent study"
evidence tier mix: "Beat positions, ending parameters, pace, caption and graphics rules are A (eight measured openings, five from 2025-26, none from 2023). Build process and story craft are B (one insider). Steps marked craft default are C. Audio levels are inferred from loudness curves, never heard."
---

# Playbook: the 16:9 cold-open trailer, start to finish

> Unofficial. This is an independent study of the Diary of a CEO (DOAC) editing style, not endorsed by DOAC. Every number says where it comes from: [A] measured on DOAC footage, [B] one clip or one insider witness, [C] craft default.

**What you will make.** One trailer: 99.6-135.4 s of picture (mean 116.1 s) in the 2025-26 look, ending on an open loop, a sub-bass hit and 3-5 s of black, plus a 9:16 version from the same edit (production choice, not a DOAC measurement). It makes a viewer commit to a roughly two-hour episode; it is not a recap and it is not built to go viral [B] (R-FMT-05, R-FMT-08).

**Full detail** lives in the chapters: [01](../docs/01-format-overview.md), [03](../docs/03-inputs-and-ingest.md), [04](../docs/04-pre-edit-story-work.md), [05](../docs/05-cold-open-trailer.md) (the core), [06](../docs/06-cutting-grammar.md), [07](../docs/07-captions-typography.md), [08](../docs/08-graphics.md), [09](../docs/09-broll-stills-archive.md), [10](../docs/10-sound.md), [11](../docs/11-colour-and-look.md), [15](../docs/15-export-delivery.md), [16](../docs/16-qa-checklist.md). Worked recipes are in [recipes.md](recipes.md). Agent version of this runbook: [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md).

**Source shorter than about 60 minutes?** The numbers in this playbook come from episodes of 79.5-126.3 min. For a 20-30 minute interview follow the craft-default plan in [05 Cold open and trailer, "Trailers for shorter interviews"](../docs/05-cold-open-trailer.md#trailers-for-shorter-interviews) and the end-to-end run in [production-process](production-process.md#4b-end-to-end-run-for-a-25-minute-interview-c).

## Before you start

| you need | why | where |
|---|---|---|
| Recording, all cameras, host listening angle | coverage for re-angling and reactions | [03](../docs/03-inputs-and-ingest.md) |
| Whole transcript with word times | the story is found by reading it | `python3 tools/transcript_tools.py <input> words.raw.json`, then `python3 process/words_convert.py words.raw.json words.json --fps 25 --roles S0=guest,S1=host` for the process file (naming: [script-and-quote-harvesting](script-and-quote-harvesting.md#tools)) |
| Research sheet, guest's own photos, clips, props | B-roll source order starts with the guest's own material (R-BRL-07) | [09](../docs/09-broll-stills-archive.md) |
| A licensed music library and an SFX source | a genre-first music audition | [10](../docs/10-sound.md) |
| Era decision, written down | never mix the 2022 and 2025-26 looks (R-FMT-02) | [01](../docs/01-format-overview.md) |

Default era if none is stated: 2025-26 current look (five of eight measured openings, plus the newest episode) [A] (R-FMT-02). The rest of this playbook is that look. The three looks (2022 legacy, 2024 transitional, 2025-26 current) are defined once in [01 The three looks](../docs/01-format-overview.md#the-three-looks); the 2022 legacy route is in "Era branch" at the end, and the 2024 look (one measured clip, 89.0 s) is covered there too.

Time budget [B] (R-ROL-01): about 2.5 days per trailer, production passes within 2 days, the rest is review and slack. One news-cycle episode went from recording to release in 6 days [B] (R-ROL-13). Set a deadline for every decision; with none, a 15-minute decision takes hours [B] (R-QA-16).

## The numbers on one card

When a number here differs from another page, [chapter 00](../docs/00-start-here.md) wins. These are the editor's targets and the measured ranges; the `doac_qa.py` fail bands are wider or shifted on purpose ([targets, measured ranges and QA fail bands](../docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands)).

| item | value | tier |
|---|---|---|
| picture length | 99.6-135.4 s, mean 116; count to the last picture frame, not the boom tail | A (R-TRL-01) |
| first image | guest in the chair, speaking, in frame 1 (6 of 8 openings; 7 of 8 start on interview footage) | A (R-TRL-05, R-TRL-06) |
| hook | no fixed length; ends where the ident beat starts (7-41 s, median 22 s) | A (R-TRL-08) |
| name time | 11-24 s after a claim hook; 36-41 s after a value or demo hook; always before the long story | A (R-TRL-17, R-TRL-18, R-TRL-24) |
| ident | one VO line per claim with a proof shot (10-12 s) or a silent card of 2.7-3.7 s | A (R-TRL-20) |
| value moment | one, first beat about 25-45 s; hide at least one item | A (R-TRL-26, R-TRL-28, R-STO-12) |
| low point | between 34% and 84% of the trailer, then contrast | A (R-TRL-35 to R-TRL-37) |
| cut rate | 5-9 shots per 10 s, median shot 1.0-1.4 s; slower in the last 30 s | A (R-CUT-01, R-TRL-40) |
| captions | beside the face, on 60-70% of seconds (about 95% only for a documentary-style cut) | A (R-CAP-02, R-CAP-07) |
| near silence before the name hit | 0.2-2.7 s, then +15 to +25 dB | A inferred (R-SND-07 for 0.2-2.7 s at the name pivot; R-TRL-39 gives 0.8-2.7 s before any hit or section change; [defined once](../docs/00-start-here.md#near-silence-defined-once)) |
| ending | open loop; optional 2.75-3.6 s listening hold; hard cut to black; sub-bass hit about -15 dBFS decaying below -40 dBFS in 1.5-4 s; black 3-5 s (1.4 s minimum) | A inferred (R-TRL-48 to R-TRL-54) |
| after the black | host message 11-44 s (11-27 s in four of five, R-TRL-59; the 44 s message is the one episode measured end to end, R-EPI-01 [B]), or the brand ident card then a host question (2026) | A (R-TRL-59); B for the 44 s message |
| loudness | about -15 LUFS integrated (-14.8 to -15.9), LRA 4-8, true peak at or below -0.5 dBTP | A (R-SND-37, R-SND-38) |
| frame rate | any; 24, 25 or 30 pass the QA script (DOAC measured 25) | A (R-ING-01) |

## Stage 1. Set up the project (about 1 hour)

1. Write the era, product (trailer), frame rate, palette mode (restrained for heavy topics, broad for light, a craft default [C], R-CAP-29), length target and approver at the top of the project notes. In an agent workflow this is `brief.json`.
2. Sequence at the source frame rate, 16:9, UHD master planned (R-ING-02) [A].
3. Label coverage: guest 3/4 medium, guest tight, guest profile, host front, host tight, host listening, wide two-shot, over-the-shoulder, reverse, props (R-ING-03). A one-camera interview works by changing crop levels (1.0-1.3x counts as an angle change, R-CUT-23).
4. Ingest the host's listening and reaction angle as a first-class angle (R-ING-04). Do not strip silences at ingest (R-ING-10).
5. Build selects in a second sequence and leave the original timeline untouched (R-ING-06). A de-fluffed pod cut is a selects tool only (R-ING-07).

## Stage 2. Read the whole transcript and write the story sheet (inside the 2.5 days)

1. Read the entire transcript before choosing a thesis, template or any clip [B] (R-STO-01). In a rush, cut thumbnail testing, never the reading (R-ROL-04).
2. Do not hand the story to an AI tool [B] (R-STO-02, R-TOOL-04). A script such as `tools/harvest_quotes.py` may point to lines worth reading; it never chooses. Detail: [script-and-quote-harvesting](script-and-quote-harvesting.md).
3. Pick the story plan by guest type (life story: journey arc; issue or expert: problem, cost, solution withheld; multi-topic: lesson and cliffhanger alternating) [A/B] (R-STO-05 to R-STO-08).
4. Pick three hook candidates; run the Jenny test (what does an ordinary viewer gain, if only the guest's fame then rebuild, R-STO-03); prefer the most surprising line (R-TRL-11); reject any that fails: guest in the chair, usable by a typical viewer, surprising, true to the episode ([Trailer Recipe A](recipes.md)).
5. Choose the moment of value (quotable, concrete; R-STO-10, R-STO-11) and the item to hide (the strongest; R-TRL-28), the low point and lift (R-TRL-35 to R-TRL-37), and the final loop with its cut type (R-TRL-49, R-TRL-50).
6. Check the packaging promise: the trailer pays off the title and thumbnail angle (R-STO-21, R-TRL-68 [C]). Fill the one-page story sheet (thesis, framing question, hooks with the chosen one, ident type, value with timecodes, low and lift, final loop, tone, genre) [C].
7. Pick the beat map from the table below and copy it into a one-page budget in seconds. Default for a 110 s claim-led trailer: hook 0-22, ident 22-30, value and story 30-90, final loop 90-110 [B].

| episode type | reference clip | length (s) | beat map | ending |
|---|---|---|---|---|
| Expert with a method | Greene 2024, Pearlman 2025 | 90-100 | claim hook 0-15; ident VO with proof shots 15-27 (or demo hook to 35, ident 41); long value stretch; second loop at about 80% | mid-clause cut, black 3 s plus boom |
| Celebrity life story | Tomlinson, Hart | 115-135 | exclusive or universal-rule hook 0-5 or 0-21; name card 21-36; backstory and low point 45-82; cost question | complete host question, listening hold, black 3-5 s |
| Thesis plus numbered framework | McConaughey | 112 | thesis cold open 0-23 in letterbox; name flashes 23-30; host question; three answers, item 4 withheld; emotional second loop | mid-clause on item 4 at 80%, then question cut |
| News or geopolitical interview | Zelenskyy | 119 | lower third 0.0; first question; chronological; proof under each fact | host question, silent guest, black 5 s, ident card |
| Demonstration or participation | Pearlman | 100 | claim 0-8; demo 8-27; payoff 27-35; ident 41; benefits; tip loop | mid-clause cut, black 1.4 s |
| Lesser-known guest | Pearlman | by type | credibility in the hook line (R-TRL-23) | per type |

Gate: the story sheet is approved by the named approver before any picture is cut (G1).

## Stage 3. Build the dialogue foundation (dialogue only: no music, no B-roll, no text) [B] (R-TRL-67)

1. Frame 1 is the guest in the chair, speaking. Never B-roll, an announcer or an anchor first. Exceptions measured: the 2022 Adesanya clip and the two-shot news interview (R-TRL-06).
2. Hook type from the menu [B] (R-TRL-10): universal rule (Hart 0-5.2); thesis ending on one word (McConaughey 0-23.5); contrarian claim or direct address (Greene 0-12.6); exclusive confession (Tomlinson 0-14.6); participation demo with payoff (Pearlman 8.4-35); first interview question (Zelenskyy 0-5.5). End the hook where the ident starts (R-TRL-08).
3. Place the ident by hook type (table above): claim hook, 11-24 s; value or demo hook, 36-41 s; name at once only for a chronological news interview. In every case before the long story (R-TRL-24). No name lower third in a 2024-26 guest trailer (R-TRL-25).
4. Build the ident as VO line per claim with a proof shot (Greene 15.0-27.1) or a silent 2.7-3.7 s card; the name is said within 2 s of the card (R-TRL-20, R-TRL-21). Component: [`../components/name-ident-card/`](../components/name-ident-card/).
5. Build the value block (aphorism, named concept, numbered list with the last item withheld, or technique demo; R-TRL-27). Give two or three points, hide at least one; do not answer the headline question (R-TRL-28, R-TRL-30).
6. Build continuous thoughts of 15-50 s re-angled across 3-11 cuts, not 3-10 s sound-bite strings (R-TRL-33). Re-angle per [editing-process](editing-process.md) and [Cutting Recipe 1](recipes.md).
7. Build the low point and lift (R-TRL-35 to R-TRL-38): no single emotion longer than about 26 s; follow the low with contrast unless it is the final beat.
8. After each value beat open a new loop (R-TRL-29). Plan one to three hard loops and at least two unpaid promises (R-TRL-51, R-TRL-58).
9. Slow the last 30 s: longer shots, a held guest or listening shot (R-TRL-40) [A].
10. Run two tests on every line: the justification test (explain each element in one line, delete what you cannot, R-TRL-66, R-QA-02) and the meaning test (a guest who heard the line would recognise it as what they said, R-TRL-63, R-QA-09). Then the Jenny test on the hook.
11. For a frankenbite, splice only to fix flow, cover the join, replay against the full episode ([Trailer Recipe C](recipes.md), [Cutting Recipe 4](recipes.md); R-TRL-62). Cover options: 0.92 s black card with sub-bass hit (Greene 11.68-12.60), host line, B-roll, caption bridge, self-announced rewind.

## Stage 4. Lock the dialogue (craft default [C])

Lock when the story sheet is satisfied, both tests pass and no open note changes the story. After lock only music, sound, text and polish change; any change to a line re-opens the tests. Do the sound-off pass on the picture (R-CUT-30, [Cutting Recipe 12](recipes.md)).

## Stage 5. Run the passes in this order, each as its own sitting [B] (R-ROL-03, R-SND-24)

| pass | do | check by | detail |
|---|---|---|---|
| music | genre first, audition up to 50-60 licensed tracks, change tone at each repeat of problem-cost-solution | listen with no dialogue: does it carry the tone of the words | [sound-design-and-style](sound-design-and-style.md) |
| sound design | near silence 0.2-2.7 s before the name hit then +15 to +25 dB; thin the last 2-9 s to -30 to -46 dBFS | no music, no dialogue first, then all three | same |
| B-roll | every shot pictures a spoken word; 25-50% non-interview in two to four blocks | watch with sound off | [`../docs/09-broll-stills-archive.md`](../docs/09-broll-stills-archive.md) |
| text | hook words on screen from the first second; stacks beside the face; one meaning per colour | frame by frame against R-CAP rules | [`../docs/07-captions-typography.md`](../docs/07-captions-typography.md) |
| graphics | hard cuts by default; name card, flashes 0.04-0.16 s, no lower third | each element has a reason | [`../docs/08-graphics.md`](../docs/08-graphics.md) |
| look | per-episode manual grade, vignette, B&W on the low point, colour back on the hope line | report before and after, never auto-apply | [colour-grading](colour-grading.md) |
| ratios | 9:16 version from the same edit | no values in any DOAC source (R-DEL-08 [C]) | [shorts-9x16](shorts-9x16.md) |

Overlays are planned as `overlays.json` and checked with `python3 qa/check_design.py overlays.json`. Before anything heavy renders, run the coverage gate: `python3 qa/coverage.py init <project>` then `check` (every registered component and every shot decided USE or SKIP with a code and reason).

## Stage 6. Build the ending (current look) [A] (R-TRL-48 to R-TRL-54, [Trailer Recipe B](recipes.md))

1. Open loop, in every 2024-26 trailer (6 of 8 openings). Pick the cut type:

| situation | do |
|---|---|
| guest's last words are a promise | cut mid-clause, black at once (Greene; last word 0.2 s before black) |
| host asks the hardest question | complete question, hold 2.75-3.6 s on the guest listening with no caption, black (Hart, Zelenskyy) |
| emotional subject | dim guest, host invitation, black (Tomlinson) |
| legacy look | finished statement, 1.5 s black |

2. For a question ending, let room tone swell about +10 dB over 2.5 s (Hart) [A inferred].
3. Hard cut to black on the beat. Sub-bass hit about -15 dBFS in a 0.25 s window (measured -11.7 to -22.7), energy under 150 Hz, decaying below -40 dBFS in 1.5-4 s (R-SND-09, R-SND-10).
4. Hold black 3-5 s (Greene 3.04, Hart 3.2, Tomlinson 4.7, McConaughey 4.12, Zelenskyy 5.17; Pearlman 1.4 minimum) (R-TRL-54).
5. Host message 11-44 s (11-27 s in four of five, R-TRL-59; the 44 s message is the one episode measured end to end, R-EPI-01 [B]), host audio starting within 0.3 s of the black ending (R-SND-11); no music tail on the host's first word. The host message is not trailer time.

## Stage 7. QA and lock (gate G4)

1. Machine check on the trailer export, picture end plus the last black, no host message:
   `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json` (use `--thr 0.06` for a one-camera edit whose angle changes are crops; leave 0.30 for a multi-camera cut). Hard checks: length 95-140 s, median shot 0.8-1.4 s, 5.5-9.5 shots per 10 s, ends on black at least 1.4 s, -19.5 to -13.0 LUFS, true peak at or below -0.5 dBTP (the script prints ffmpeg's dBFS label and records in `peak_kind` whether it read a true or a sample peak; re-measure the delivered file if it says sample peak), first frame not black. A 2024-look trailer (about 90 s) fails only the length check in `current` mode: expected, write the reason. What to change when a check fails: [when a QA check fails](../docs/16-qa-checklist.md#when-a-qa-check-fails).
2. Optional: `python3 tools/measure.py <workdir> trailer.mp4` for shot sheets, black, silence and loudness; `python3 tools/caption_clear.py trailer.mp4 captions.json` to prove no caption overlaps a face (needs opencv-python). A FAIL is a prompt to look at the frame, not a verdict (R-QA-20).
3. Work [16 QA checklist](../docs/16-qa-checklist.md), and the six known checklist items (hook, respect the audience, respect the guest, moment of value, justification, first principles).
4. The 100% test: a good idea you cannot finish stays out; never release a trailer you are not happy with (R-QA-03, R-QA-04). Do not show the trailer to the guest before release (R-QA-22).
5. Export per [15](../docs/15-export-delivery.md): sequence frame rate, 16:9 UHD master, about -15 LUFS, true peak ceiling near -1 dBTP [C]. Private-link upload to check monetisation flags (R-DEL-06).

## Era branch: the 2022 legacy look [A] (R-TRL-02, R-TRL-57, R-TRL-60)

| step | 2022 legacy | 2025-26 |
|---|---|---|
| bumper | 7.3 s title card with subscribe click, 0.7 s black | none |
| length | 57-60 s | 99.6-135.4 s |
| captions | none | on frame 1 and through |
| ending | finished statement, strobe or cut to black | open loop |
| black | 1.5 s | 3-5 s |
| after black | host "without further ado", title card again | host message or ident card |

Run `doac_qa.py --mode legacy` for this look only. Never mix the two. The 2024 transitional look (Greene, one clip) is a third route: no bumper, captions burned in, about 90 s (R-TRL-03), open loop, boom, 3 s of black, host message; run `--mode current` and expect one length FAIL ([01](../docs/01-format-overview.md#the-three-looks)).

## Common mistakes

- Opening on B-roll, an announcer or an anchor (R-TRL-06, R-QA-13).
- Forcing a 3-5 s or 10-15 s hook; applying a 1:30 cap (R-TRL-04, R-TRL-08).
- Giving every answer, or making every beat a cliffhanger (R-TRL-28, R-TRL-51).
- Changing what a guest meant, or shortening an emotional beat after pushback (R-TRL-63, R-QA-10).
- Counting the boom tail as trailer length (R-TRL-01).
- Using outside rebuild values (statement counts, 30% and 80% interrupts) as DOAC rules (R-QA-18).
- Fixing music, text and B-roll in one sitting instead of in passes.

## Evidence limits

Eight openings, none from 2023. No retention or click data. Levels were inferred, never heard. DOAC's fonts, music genre and boom sound are unknown; choose by the class given in the chapter and say so in your delivery notes. Steps flagged [C] are craft defaults. Platform versions have no stated sizes.
