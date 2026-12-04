---
title: "Playbook: script and quote harvesting (read, harvest, choose, write the story sheet)"
summary: "From a recording to an approved one-page story sheet: transcribe with word times, read the WHOLE transcript, use tools/harvest_quotes.py as a finder (never a chooser), pick three hook candidates, one moment of value and its withheld item, a low point and lift, the final loop, then run the Jenny test, the three hats and the meaning test."
status: "working draft, unofficial independent study"
evidence tier mix: "The method is B (one insider witness). The measured results it must satisfy (idea first and name later, one value moment, open-loop ending) are A. The thesis, framing-question, scoring rubric and story-sheet formats are craft defaults (C). The script's scoring is a transparent heuristic, not a DOAC method."
---

# Playbook: script and quote harvesting

> Unofficial independent study. The insider's story craft is one witness (B) across four interviews. The harvest script ranks windows of speech with a plain keyword score; it cannot judge a story. Rule: read the whole transcript yourself (R-STO-01) and never hand the story choices to an AI tool (R-STO-02, R-TOOL-04).

**What you will make.** `words.raw.json` then `words.json` (the transcript with word times and speakers; see the table below for which tool takes which), a harvest table of candidate lines, and an approved **story sheet** (`story-plan.json` in an agent run, or one page): thesis, framing question, three hook candidates with the chosen one and why, ident type, moment of value with timecodes, the item to hide, low point and lift, final loop with cut type, title and thumbnail promise, tone and genre. Chapter: [04 Pre-edit story work](../docs/04-pre-edit-story-work.md). Recipes: [Story Recipes 1-4 and 10](recipes.md), [Trailer Recipe A](recipes.md).

## Tools

| tool | what it does | command |
|---|---|---|
| `tools/transcript_tools.py` | normalises AssemblyAI JSON (words in ms), Whisper `verbose_json` (segments[].words[]) or plain SRT (word times interpolated) to the repo's **raw words** file, `words.raw.json`: `{"source", "words":[{"text","start","end","speaker"}]}` in seconds. No network, no key | `python3 tools/transcript_tools.py engine-output.json words.raw.json` |
| `process/words_convert.py` | converts `words.raw.json` to the process schema `words.json` (word ids, `t0` and `t1`, a speakers table with roles) that `process/validate.py`, the cut plan and the variants read | `python3 process/words_convert.py words.raw.json words.json --fps 25 --roles S0=guest,S1=host --check "Name One,Name Two"` |
| `tools/harvest_quotes.py` | ranks windows of speech as candidate HOOK / VALUE / LOW / LIFT / LOOP lines with a transparent score and writes a JSON and a Markdown table | `python3 tools/harvest_quotes.py words.raw.json --top 12 --out harvest.json --md harvest.md` (it also accepts `words.json`, the process format, and engine files; the format is detected) |

Transcribe with any speech-to-text service that gives word times and speaker labels (the choice is yours; no DOAC tool is known). Check names, numbers and brands by ear: transcripts get them wrong. SRT input has interpolated word times, so re-time any cut you take from it against the audio.

## Stage 1. Read the WHOLE transcript before anything else [B] (R-STO-01, R-ING-05)

1. Read it end to end (on a tablet if travelling). Reading comes before choosing a thesis, template, or any clip. If the clock is short, cut thumbnail testing and never the reading (R-ROL-04).
2. Keep two documents: a notes page of topics and a document where the chosen lines are typed in order ([Story Recipe 1](recipes.md)). Mark moments on a selects sequence ([03](../docs/03-inputs-and-ingest.md)). Outside colour schemes (green use, orange maybe, red questions) are scaffolding only [C] ([Story Recipe 10](recipes.md)). The insider's team once used a roughly 1-hour pod cut of the best bits as a selects tool; it is never the long-form edit (R-ING-07).
3. Read the research sheet alongside: the guest's most-watched moments, family, props, favourite music (R-ROL-09, R-STO-19).
4. Note: any line you marked before running the script is yours; the script comes after, so it cannot anchor you.

## Stage 2. Run the harvest as a finder, not a chooser

1. Run the command above. The script splits speech into sentences (a pause over 0.7 s ends one), builds windows of 8-45 words up to 4 sentences (hooks: 6-25 words, up to 2 sentences), and scores each window per kind.
2. The score is transparent. Positive: emotion words (up to 3), numbers (up to 2), claim phrases ("the truth", "most people", "the one thing", "the mistake"), capitalised names, "you/your". Negative: filler words, a weak start ("and", "so", "but", "because"), distance from an ideal length (about 16 words for a hook, 28 otherwise). Kind boosts: hook +0.8 per question mark; low adds low-point words (failed, died, alone, shame, regret); lift adds recovery words (learned, changed, finally, built, hope); value adds claim phrases, "you" and numbers; loop adds an unfinished end or a question. The top candidates are non-overlapping.
3. Treat the table as a list of places to re-read. Discard high-scoring junk (a funny aside, a fame line). Add lines the script missed: it knows nothing of context, irony or the bridge between topics (R-STO-02 notes AI misses exactly that).
4. Output is paraphrase-safe: keep quoted text in your private working files; in anything you publish, paraphrase or quote under 15 words with the source id.

## Stage 3. Pick the story plan by guest type [A/B] (R-STO-05 to R-STO-08)

| guest | plan | hook | rules |
|---|---|---|---|
| celebrity or life story | journey arc: low point, rise, cost, a last unpaid question; centre the climb and the comedown, not the success | universal rule or exclusive confession, not the CV | R-STO-05, R-STO-06, R-STO-14, R-TRL-10 |
| expert with several topics | alternate lesson and cliffhanger (about six loops in the insider's example; measured trailers show two to three); data hat for topics; framework with the last item withheld | contrarian question to the viewer | R-STO-08, R-STO-10, R-STO-15 to R-STO-17 |
| issue or news (grim) | problem, cost, solution withheld; repeat once or twice with a change of music and tone; do not end positive | first interview question and a human admission | R-STO-07, R-STO-09, R-TRL-61 |
| performer or demonstrator | participation hook paid off inside the hook; teachable promise; name late | demo then payoff | R-STO-04, R-TRL-14, R-TRL-18 |
| unknown guest | credibility in the hook words; strong statements | claim with credential | R-STO-24, R-TRL-23 |
| head of state | name at 0.0, first interview question, chronology | the first question | R-TRL-19, R-TRL-61 |

Choose the emotion by goal and guest: uplift for a how-to; do not leave a grim topic feeling positive when the aim is action (R-STO-09). Choose the genre first and copy its codes for fonts, B-roll and music; a genre flip on one word is allowed (R-STO-20, R-TRL-42 [B]).

## Stage 4. Three hook candidates, then test each [B] ([Story Recipe 2](recipes.md))

1. List what makes the guest famous. Write down three hook candidates (the hook is a line or two; measured hooks end where the ident begins, 7-41 s, median 22 s).
2. **Jenny test** (R-STO-03, R-TRL-12): a fictional ordinary viewer, a woman with a normal 9-to-5. What does Jenny gain? If the answer is only the guest's fame or success, rebuild around something she can use. The insider's method is not described beyond this question.
3. Prefer the most surprising line, ideally something unexpected from the person (R-TRL-11). Prefer an exclusive and keep the event unspecified so the audience supplies it (R-TRL-13, R-STO-14).
4. Check the candidate against the measured hook menu: universal rule, thesis ending on one word, contrarian claim or direct address, exclusive confession, participation demo, first interview question (R-TRL-10), and against the guest-type table above.
5. Reject any candidate that fails a gate: guest in the chair and speaking; usable by a typical viewer; surprising; true to the episode (the line is what the guest meant, R-QA-09).
6. Optional scoring (craft default [C], not DOAC): score each candidate 0-2 on Jenny gain, surprise, specificity (a number or a concrete image), self-contained in under about 25 words, and fit with the title angle. A candidate with a 0 on Jenny gain or on truth is out regardless of total. The numbers only help you compare; the director decides.
7. A thumbnail line is never the trailer's first line (0 of 8 verbatim, R-PKG-09). A hook pulled from later in the episode needs a bridge that repairs the order (R-TRL-65).

## Stage 5. Value, withheld item, low point, lift, final loop [A/B]

| item | choose | rules |
|---|---|---|
| moment of value | one free tip, framework, named concept or technique a viewer could keep; quotable and concrete; plan its first beat at about 25-45 s, after the hook and ident, not inside the first 10 s | R-STO-10 to R-STO-12, R-TRL-26 [A] |
| item to hide | give two or three points and hide at least one, the strongest; do not give the answer to the headline question | R-TRL-28, R-TRL-30 [A/B] |
| low point | between 34% and 84% of the trailer; follow with contrast; no emotion longer than about 26 s | R-TRL-35 to R-TRL-38 |
| lift | the hopeful line where colour returns | R-TRL-36, R-LOOK-06 |
| final loop | the biggest unanswered question the viewer cares about; choose the cut type now: mid-clause, complete host question with the guest listening, or host invitation | R-TRL-49 [A], R-TRL-50 [B] |

Unpaid promise: the loop you open at the end must be a real unpaid promise (at least two in the trailer, R-TRL-58).

## Stage 6. Three hats, one at a time [B] (R-STO-15 to R-STO-17, [Story Recipe 3](recipes.md))

Story is the top hat, marketing the baseball cap, data the hard hat. A cut fails if it has only one of them. When you use the data hat (most-searched topics, most-watched clips), bring the top topic early, but pull it into the storyline with a bridge; never insert it lazily. Known click words appear integrated, not shouted. If the story hat and a data topic conflict, the story hat decides.

## Stage 7. Respect and meaning checks [B] (R-QA-09, R-QA-11, R-TRL-63, R-TRL-64)

- Simplest terms; no trigger word unrelated to the episode; no hook harsher than the guest deserves.
- Never change what the guest meant: replay each chosen line in context. A "yes" cannot become a "no".
- Do not turn the insider's gender psychology into a rule (R-QA-21).
- Let a vulnerable moment breathe (R-QA-10).

## Stage 8. Write the story sheet and get the yes (gate G1)

Fill the one-page sheet [C]: thesis (what this episode gives a viewer in one sentence); framing question (the biggest question it leaves open; it becomes the final loop and its answer is NOT in the trailer); hook candidates 1-3 with the chosen one and the reason; ident type (VO per claim with proof shots, or a 2.7-3.7 s card); value with timecodes and the item to hide; low and lift with timecodes; final loop with cut type; title and thumbnail promise and where it lands in the trailer; tone, genre, template. One named approver says yes before cutting starts. In an agent workflow validate `story-plan.json` against `process/schemas/story-plan.json`; the director, not an agent, picks the hook (`brief.json` field `ai_policy.agents_choose_story` stays false).

## Checks

- [ ] Whole transcript read by a human; marks exist from before the script ran.
- [ ] Three hook candidates, the chosen one passes the Jenny test, starts on a guest in the chair, and is true to the episode.
- [ ] One value moment with timecodes, one hidden item.
- [ ] Low point 34-84%, lift identified; final loop and cut type chosen; answer to the framing question not planned into the trailer.
- [ ] Hook checked against the title and thumbnail promise (R-TRL-68 [C]).
- [ ] Meaning test passed on every selected line.

## Common mistakes

- Leading with the guest's fame and success (R-STO-03, R-STO-05).
- Letting the harvest score choose the hook (R-STO-02).
- Using an outside rule: 7-13 bold statements, questions at 30% or under, interrupts at 30% and 80% (R-QA-18 [A] against it).
- Inserting a data topic without a bridge; wearing all three hats at once (R-STO-16, R-STO-17).
- Giving away the answers; making every beat a cliffhanger (R-QA-14).
- Repeating "best value first" or odd list lengths as DOAC rules (R-TRL-31, R-TRL-32 [C]).

## Evidence limits

The insider's method beyond the Jenny, surprise, amygdala and relevance tests is not given; the three-candidate assembly, thesis, framing question, rubric and story sheet are our craft defaults [C]. Nine of the insider's fifteen checklist items are unknown. No performance data exists for any hook, title or thumbnail.
