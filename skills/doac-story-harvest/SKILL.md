---
name: doac-story-harvest
description: "Find the story in a DOAC-style interview before any cutting. Use when the user says: find the hook, pick the best quotes, harvest the transcript, what should the trailer be about, three hook candidates, Jenny test, story sheet, moment of value, low point, final loop, what do we hide, score these quotes, which line opens the trailer. Reads the WHOLE transcript, proposes three hook candidates, one moment of value with a withheld item, a low point and lift, and a final loop, runs the Jenny test, three hats and meaning test, and scores candidates with tools/harvest_quotes.py. The director chooses; the skill never does."
title: "Skill: doac-story-harvest (read, harvest, propose, test, story sheet)"
summary: "From words.json to an approved one-page story sheet: read everything, run the harvest script as a finder, shortlist three hooks, pick the value moment and the item to hide, mark the low point and lift, choose the final loop and cut type, and run the Jenny, three-hats and meaning tests. Gate G1."
status: "working draft, unofficial independent study"
evidence tier mix: "The method is B (one insider across four interviews). The measured results it must satisfy (idea first and name later, one value moment, open-loop ending) are A. Thesis, framing question, scoring rubric and story-sheet format are craft defaults (C). The script score is a transparent heuristic, not a DOAC method."
---

# doac-story-harvest

Unofficial independent study. Stages 2 and 3 of [`../../process/AGENTIC-PROCESS.md`](../../process/AGENTIC-PROCESS.md), gate G1. Distils chapter [04 Pre-edit story work](../../docs/04-pre-edit-story-work.md) and [script-and-quote-harvesting](../../playbooks/script-and-quote-harvesting.md); recipes in [recipes](../../playbooks/recipes.md) (Story Recipes 1-4, 10; Trailer Recipe A). Agent role: story-editor proposes, the director chooses, evidence-auditor checks. Previous skill: [doac-ingest-and-prep](../doac-ingest-and-prep/SKILL.md). Next: [doac-trailer-16x9](../doac-trailer-16x9/SKILL.md).

## Inputs

`words.json` (the process schema, word ids such as `wa001`; the file the cut, caption and variant stages read), `words.raw.json` (the plain `{source, words:[{text,start,end,speaker}]}` harvest input in seconds), `research.md`, `brief.json` (guest type, era, tier C opt-ins), the title and thumbnail angle if already tested. Two names, two jobs: `tools/transcript_tools.py` writes `words.raw.json`; `process/words_convert.py` turns it into `words.json`; `tools/harvest_quotes.py` reads either (it detects the format), so you can harvest straight after transcribing. If you only have an engine file (AssemblyAI, Whisper, SRT) see [doac-ingest-and-prep](../doac-ingest-and-prep/SKILL.md) step 4. A tiny fictional input to try the tools on is `tools/sample/words.sample.json`.

## Steps

1. **Read the WHOLE transcript before choosing anything.** A person reads it end to end; reading comes before thesis, template or clip [B] (R-STO-01, R-ING-05). Mark moments yourself first so the script cannot anchor you. If time is short, drop thumbnail testing, never the reading (R-ROL-04).
2. **Run the harvest as a finder, not a chooser.**
   `python3 tools/harvest_quotes.py words.raw.json --top 12 --out harvest.json --md harvest.md` (or `words.json`; same result)
   It splits speech at pauses over 0.7 s, builds windows of 8-45 words (hooks 6-25 words), and scores HOOK, VALUE, LOW, LIFT and LOOP lines by emotion words, numbers, claim phrases, "you", filler and weak starts. Treat the table as places to re-read. Discard junk, add lines it missed; it knows nothing of context or irony.
3. **Pick the story shape by guest type** [A/B] (R-STO-05 to R-STO-08): life story is a journey arc centred on the climb and the comedown, not the success; an expert with several topics alternates lesson and cliffhanger; an issue or news guest uses problem, cost, solution withheld and does not end positive (R-STO-09); a performer or demonstrator opens with a participation hook; a head of state starts with the first interview question (R-TRL-61).
4. **List three hook candidates.** The hook is a line or two; measured hooks end where the ident begins (7-41 s, median 22 s) (R-TRL-08 [A]). Prefer the most surprising line, ideally unexpected from this person (R-TRL-11); prefer an exclusive and keep the event unspecified (R-TRL-13). A hook pulled from later in the episode needs a bridge (R-TRL-65). A thumbnail line is never the trailer's first line (R-PKG-09 [A]).
5. **Run the Jenny test on each:** what does a fictional ordinary viewer (a woman with a normal 9-to-5) gain? If the answer is only the guest's fame, rebuild around something she can use (R-STO-03, R-TRL-12 [B]). Reject any candidate that is not a guest in the chair speaking, not usable by a typical viewer, not surprising, or not true to the episode (R-QA-09).
6. **Optional scoring (craft default, C):** 0-2 each for Jenny gain, surprise, specificity, self-contained in under about 25 words, fit with the title angle. A 0 on Jenny gain or truth is out regardless of total. The numbers help comparison; the director decides.
7. **Choose the moment of value:** one free tip, framework, named concept or technique, quotable and concrete, first beat at about 25-45 s [A] (R-STO-10 to R-STO-12, R-TRL-26). **Choose the withheld item:** give two or three points, hide at least one, the strongest; do not answer the headline question [A] (R-TRL-28, R-TRL-30).
8. **Choose the low point and lift:** low point between 34% and 84% of the trailer, follow with contrast, no single emotion longer than about 26 s [A] (R-TRL-35 to R-TRL-38). The lift is where colour returns.
9. **Choose the final loop** (the biggest unanswered question the viewer cares about) and its cut type: mid-clause, complete host question with the guest listening, or host invitation [A] (R-TRL-49, R-TRL-50). Plan at least two unpaid promises (R-TRL-58).
10. **Wear three hats, one at a time:** story (top hat), marketing (baseball cap), data (hard hat). A cut fails with only one; the story hat decides conflicts; bring a data topic in with a bridge, never lazily [B] (R-STO-15 to R-STO-17).
11. **Meaning and respect checks:** simplest terms; no trigger word unrelated to the episode; no hook harsher than the guest deserves; replay each line in context so a "yes" cannot become a "no" [B] (R-QA-09, R-QA-11, R-TRL-63). Let a vulnerable moment breathe (R-QA-10). Do not turn the insider's gender psychology into a rule (R-QA-21).
12. **Write the story sheet** (one page, `story-plan.json`): thesis, framing question (becomes the final loop; its answer is NOT in the trailer), three hooks with the chosen one and why, ident type, value with timecodes and the item to hide, low and lift, final loop with cut type, title and thumbnail promise, tone, genre, template. Validate against `process/schemas/story-plan.json`. The director sets `chosen_by: director` and attests `director_read_transcript: true`.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/transcript_tools.py" engine-output.json words.raw.json          # engine file -> raw words (seconds)
python3 "$DOAC_PLAYBOOK/process/words_convert.py" words.raw.json words.json --fps 25 --roles S0=guest,S1=host --check "Name One,Name Two"
python3 "$DOAC_PLAYBOOK/tools/harvest_quotes.py" words.raw.json --top 12 --out harvest.json --md harvest.md
python3 "$DOAC_PLAYBOOK/process/validate.py" project/                                       # story-plan.json, words.json
# no footage yet? try the tools on the fictional sample:
python3 "$DOAC_PLAYBOOK/tools/harvest_quotes.py" "$DOAC_PLAYBOOK/tools/sample/words.sample.json" --top 5 --out harvest.json
```

## Outputs

`harvest.json`, `harvest.md`, notes, `story-plan.json`. Gate G1: one named approver says yes in writing before any picture is cut.

## QA gates

- `python3 process/validate.py <project>` passes `story-plan.json`.
- Evidence-auditor confirms each rule cited has the right tier.
- Checklist: whole transcript read by a human; three hooks; chosen hook passes Jenny, starts on a guest in the chair, is true; one value moment with timecodes; one hidden item; low point 34-84%; final loop and cut type chosen; hook, title and thumbnail make one promise (R-TRL-68 [C]).

## Common mistakes

- Leading with fame and success (R-STO-03, R-STO-05).
- Letting the harvest score or an AI choose the hook (R-STO-02, R-TOOL-04).
- Using an outside rule (7-13 bold statements, questions at 30% or under, interrupts at 30% and 80%) as DOAC's (R-QA-18).
- Giving every answer, or making every beat a cliffhanger (R-QA-14).
- Inserting a data topic without a bridge; wearing all three hats at once.
- Repeating "best value first" or odd list lengths as DOAC rules (R-TRL-31, R-TRL-32, tier C).

## Evidence limits

The insider's method beyond the Jenny, surprise, amygdala and relevance tests is not given; nine of the insider's fifteen checklist items are unknown. The three-candidate assembly, thesis, framing question and rubric are our craft defaults. No performance data exists for any hook. Keep quoted transcript text in private working files; in anything you publish, paraphrase or quote under 15 words with the source id.
