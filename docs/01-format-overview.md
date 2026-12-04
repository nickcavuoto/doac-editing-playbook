---
title: "01. Format overview: what DOAC optimises for"
summary: "What the DOAC product is, what the trailer is for, which grammar applies where, and how to choose an era and a product before touching footage."
status: "working draft, unofficial independent study"
evidence: "Mostly A for the format facts (measured), B for the intent behind them (one insider witness)."
---

# 01. Format overview: what DOAC optimises for

**Goal** Know what the product is, what the trailer is for, and which grammar applies where, before touching footage.

**Time budget** Not stated.

**Evidence** Mostly A for the format facts (measured), B for the intent behind them (one insider).

Previous: [00 Start here](00-start-here.md). Next: [02 Roles, workflow, turnaround, review chain](02-roles-workflow.md).

## Inputs

- The episode brief: guest, recording date, release date, era target.
- The era table in [00 Start here](00-start-here.md).

## The three looks

This is the one place the looks are defined. Other chapters point here. 2023 was not sampled, so the dates where one look turns into the next are unknown.

| look | measured on | trailer picture length | what differs | `qa/doac_qa.py` mode |
|---|---|---|---|---|
| 2022 legacy | Adesanya (2022-03), Grover (2022-05); n=2 [A] | 57.5 and 59.7 s, after a 7.3 s show bumper | bumper first; no burned captions; a finished (closed) ending, 1.5 s of black; host line "So without further ado" then a title card; Adesanya opens on tunnel B-roll and an announcer (R-TRL-06) | `--mode legacy` (length 55-62 s) |
| 2024 transitional | Greene (2024-03); n=1 [B] | 89.0 s (R-TRL-03; the insider also says "90 seconds") | no bumper; captions burned in; open loop ending with a sub-bass boom and 3.04 s of black; host message after the black; loudness about -17 (150 s file) | `--mode current`, with one expected FAIL (below) |
| 2025-26 current | McConaughey (2025-09), Pearlman (2025-10), Tomlinson (2025-10), Hart (2025-11), Zelenskyy (2026-10, a news-interview variant); n=5 [A] | 99.6-135.4 s, mean 116.1 | as the 2024 look, plus a longer trailer; a boom in three of the five, a card hit in one, none in Pearlman; the DOAC ident card after the black in 2026-10 | `--mode current` |

How to read the 2024 row: it is one file, so which of its traits are the era's and which are that trailer's cannot be told. Use it when a brief asks for "the 2024 look" and say that it rests on one clip.

Running the script on a 2024-look trailer: use `--mode current`. The measured 2024 file (89.0 s) fails the picture-length check, whose band is 95-140 s; every other hard check passes on it (median shot 1.12 s, 6.97 shots per 10 s, -18.9 LUFS, true peak -2.8, black 3.04 s). Treat that single length FAIL as expected, write the one-line reason ("2024 look, about 90 s, R-TRL-03") in the QA record (R-QA-02), and read the rest of the report normally. Do not use `--mode legacy` for it: that mode expects a 55-62 s closed ending.

Wording in the other chapters: "2024-26" means the two looks without a bumper taken together (where a rule was measured on all six); "current" and "2025-26" mean the five newest openings; "legacy" means 2022.

## Steps

1. State the trailer's job in one line: make a viewer commit to the full episode (about two hours), not go viral [B] (R-FMT-05). Retention is the first success signal, comments and likes second [B] (R-FMT-08). The insider's best long-form trailer held "high 60s %" at 2 min; no episode named and no DOAC data is in the sources [B].
2. Put value and the promise before reach [B] (R-FMT-06). Viewers who leave are "empty views". Do not chase a spike.
3. Know the weights the insider gives to a podcast's success: guest about 50, title and thumbnail 15-20, trailer 10, audio and video quality 10, host 10 [B] (R-FMT-09, R-PKG-16). This is his judgement and is not measured. Use it to set expectations: editing does not rescue a weak guest. Do not use it as a reason to skip the trailer.
4. Treat the format as film and TV trailer craft on a conversation [B] (R-FMT-07): one arc over the whole episode. The earlier promo was one 60-90 s clip of the "most interesting part"; the insider rejected it, and also rejected stitching 3-4 clips (R-CLP-20) [B].
5. Build the episode as one long conversation of 79.5-126.3 min in the sample, fronted by a trailer. The opening block is: trailer, black card, host solo message or DOAC ident, then the interview [A] (R-FMT-01).
6. Choose the era (table in [00](00-start-here.md)) [A] (R-FMT-02). 2022: bumper, 57-60 s trailer, finished ending, "So without further ado", no captions. 2024 (one file): no bumper, 89 s, open loop, sub-bass boom, 3 s of black, host message. 2025-26: no bumper, 99.6-135.4 s, open loop, sub-bass boom in most, black 3-5 s (1.4 s in one), then host message (2025) or DOAC ident card (2026-10). The three looks are defined above.
7. Size the trailer at 1-2.3% of runtime (1.1% Adesanya, 1.2% Greene and Grover, 1.5% McConaughey, 1.6% Tomlinson, 1.8% Zelenskyy, 2.1% Pearlman, 2.3% Hart) [A] (R-FMT-03). Do not scale it down for a longer episode. Every episode behind that ratio ran 79.5-126.3 min; for an interview of 20-30 minutes see "Trailers for shorter interviews" in [05](05-cold-open-trailer.md#trailers-for-shorter-interviews). The "90 seconds" the insider quoted in 2024 is the 2024 figure; current trailers run 1:40-2:15 (R-TRL-01).
8. Keep two grammars apart [A] (R-FMT-10):
   - Trailer: about 32-53 cuts per minute, captions on 60-95% of seconds, graphics, sound design.
   - Conversation body: about 3 cuts per minute, no captions, no graphics except archive photo cards and sponsor machinery.

   Do not carry trailer rules into the body (R-EPI-10). The body is covered in [12 The full episode edit](12-full-episode.md).
9. Know the three products and keep their grammar separate: trailer, Clips-channel clip, vertical short [A] (R-CLP-01). They differ in length, cut rate, captions, brand treatment, opening and ending (table in [13 Clips and shorts](13-clips-and-shorts.md)).
10. Release on a Monday or Thursday at about 08:00 UK time (8 of 8 sampled uploads; all five from 2025-26 are Thursdays) [A] (R-FMT-04, R-PKG-28). This is a metadata fact, not an editor setting; plan the lock date back from it.
11. Decide the hook and the look in [04](04-pre-edit-story-work.md) and [05](05-cold-open-trailer.md), not here.

## Decision points

| situation | do | rule |
|---|---|---|
| Matching a 2022 episode | Bumper, 57-60 s trailer, finished ending, host "without further ado", title card again | R-FMT-02, R-GFX-01, R-GFX-04 |
| Matching a 2024 episode (one file measured) | No bumper, about 90 s trailer, open loop, black 3 s, host message, then interview; `doac_qa.py --mode current` will FAIL its length check, which is expected | R-FMT-02, R-TRL-03, R-EPI-02 |
| Matching a 2025 episode | No bumper, 99.6-135.4 s trailer, open loop, black, host message 11-44 s, then interview | R-FMT-02, R-TRL-01, R-EPI-02 |
| Matching a 2026 episode | Trailer, black about 5 s, DOAC ident card, host question with audio-track card | R-GFX-05, R-GFX-51, R-EPI-03 |
| Guest speaks, no break needed | Follow the speaker, about 3 cuts per minute, keep the pauses | R-EPI-06 to R-EPI-09 |
| No era stated | Use 2025-26: the sample has five current openings and the newest episode (2026-10) | R-FMT-02 |
| The brief asks for a "clip" or a "short" | It is a different product: go to [13](13-clips-and-shorts.md), not [05](05-cold-open-trailer.md) | R-CLP-01 |

## Checks before you move on

- [ ] Era written at the top of the project notes.
- [ ] Product chosen (trailer, clip, short) and its chapter opened.
- [ ] You can say the trailer's job in one line (conversion, not reach).
- [ ] Trailer length plan is 1-2.3% of runtime or the era's measured range, not scaled down for a long episode.

## Common mistakes

- Shortening the trailer for a two-hour episode, or applying an "under 1:30" cap. That cap is from an outside teacher's own data and is contradicted by measurement (R-TRL-04, R-QA-18) [A].
- Carrying trailer captions, effects and cut rate into the conversation body (R-FMT-10).
- Using the 2022 bumper in a current trailer (R-TRL-02).
- Repeating "400 trailers", "15 million subscribers" or "100 thumbnails per video" as DOAC facts. They are host or unverified claims.

## Reference frames

Look these up on YouTube by video id and time. No images ship with this playbook.

| source | time | what it shows | rules |
|---|---|---|---|
| Grover episode, video id PjSFlFqxyGc | 0.5-29.5 s (file time, one frame per second) | The 2022 legacy look: show bumper with subscribe cursor, guest on a mic'd table, archive footage of a basketball star, numbered credential cards, a name card. | R-TRL-02, R-TRL-07, R-TRL-20 |
| Hart episode, video id 5sCGZAcXKWg | 3.9, 12.4, 29.9, 36.5 s | The 2025 current look for comparison with the 2022 frames above: stacked white caption card with one red word, green glowing "30X", green "RIGHT", and a first-name card in a wide window with the guest in front of the letters. | R-TRL-09, R-TRL-18 |
| Grover episode, video id PjSFlFqxyGc | 70-87 s (file time) | The 2022 handoff after the trailer: host to camera in a dark set, an aerial of a house, then a "THE DIARY OF A CEO WITH STEVEN BARTLETT" title card over a studio. | R-TRL-60 |
| McConaughey full episode, video id QMzxNfX-uAg | about 190-192 s | Roadmap bar over the host: a thin white line with dots and four chapter labels along the bottom (192 s frame, viewed); the 190 s frame is the standard interview host grade for comparison. Optional device, seen in one episode only ([12](12-full-episode.md)). | R-EPI-02, R-EPI-04, R-EPI-17 |
| McConaughey full episode, video id QMzxNfX-uAg | 7566 s | Episode end card: subscribe with a hand-drawn arrow, white DOAC block, empty circle, two empty rectangles, "you'll love these!" and a camera-brand credit (viewed). | R-EPI-16 |

## Gaps

- No retention, click-through or A/B data exists in any source. Every "why" is the insider's or ours (C).
- The full-episode measurements come from one episode (McConaughey); most body rules are B ([12](12-full-episode.md)).
- 2023 was not sampled, so when the format changed is unknown (the 2024 Greene trailer is the only bridge, and it is one file).
- Every episode measured is 79.5-126.3 min. Nothing here is measured for a short interview.
- Who edits the long-form is not described by any source. Craft default: give the long-form its own owner and its own pass order (not DOAC evidence).
