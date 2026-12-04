---
title: The agentic process, A to Z
summary: How a human director and a team of AI agents produce a DOAC-style package (trailer, clips, shorts, carousel, packaging) in 16 stages and six human gates, with real numbers, rule ids, artifacts and failure modes at every stage.
status: draft for review; unofficial independent study; the staging and the agent split are a craft default, the numbers inside each stage carry the tier of the rule they come from
evidence tier mix: "stage order and gates: C (craft default, built on the insider's pass order, R-ROL-03, tier B); every numeric target inside a stage keeps the tier of its rule id (188 A, 237 B and 42 C in the ledger as a whole, tier shown at each use); nothing here is a DOAC process document"
---

# The agentic process, A to Z

This is the working process for making a DOAC-style package with one human director and a set of AI agents. It starts at the brief and ends at the archive. It is long on purpose: every stage says who does it, what goes in, what comes out, what the human must sign, how to check it, which rule ids and chapters ground it, and how it usually goes wrong.

Read it with three things open: the rule ledger ([reference/RULE-INDEX.md](../reference/RULE-INDEX.md), data in `reference/rules.json`), the chapters in [docs/](../docs/00-start-here.md), and the component library in [components/](../components/registry.json).

**What this is not.** It is not DOAC's own process. DOAC has published none. The only first-hand description of how its trailer line works is one insider's account (single witness, tier B): a conveyor belt of four editors, a fixed pass order, and a rule that people, not AI, choose the story (R-ROL-02, R-ROL-03, R-STO-02). This document turns that account plus the measured evidence into a process that agents can follow. The stage split, the artifact names, the gates and the agent roles are a craft default (tier C). The numbers inside the stages are measured or reported, and each keeps its own tier.

This is an unofficial, independent study. Describe the format in your own words. Never put DOAC's name, logo or screenshots on your own work (see the brand caveat at the end).

## 1. Principles

1. **The director owns the story.** Agents propose; the director chooses. The insider says handing the hook or the script to an AI "did not work" (R-STO-02, R-TOOL-04, R-QA-17; tier B, single witness). AI is for polish, research, bookkeeping and checking.
2. **Scripts for bulk, agents for judgement.** Anything a script can compute (transcript clean-up, cut-list maths, loudness, schema checks, coverage) is a script. An agent is spent where taste, reading or argument is needed: the story, the hook shortlist, the review. See section 12.
3. **Every claim has a tier.** An agent that relies on a rule says which rule, which tier (A measured in several openings, B single source, C craft default or outside rebuild) and the basis label. A claim with no rule id is "Craft default (C)". Section 7 gives the format.
4. **Artifacts, not chat.** Each stage reads files and writes one file. The files are JSON that validates against `process/schemas/`. A decision that is not in an artifact did not happen.
5. **One writer per artifact.** Only the owning role writes a file. Others file findings against it.
6. **Plans are cheap, renders are not.** Nothing heavy renders before gate G3. Plans, previews and contact sheets are light and run all day.
7. **Agents cannot hear.** Every sound claim carries a method (`measured`, `listened` by a person, or `read`). An agent never writes "sounds good". The listen pass is human.
8. **Never change what a guest meant.** A "yes" cannot become a "no" (R-QA-09, R-TRL-63). Every splice carries a meaning check.
9. **Colour is reported, not applied.** An agent measures, shows a before and after, and waits for a yes. It never grades silently.
10. **Honest limits.** The ledger has 467 rules: 188 tier A, 237 tier B and 42 tier C. A tier C rule is a suggestion. The director opts in to tier C features by name (coverage SKIP code e).

## 2. Roles and hand-offs

Two humans and seventeen agent roles. A small team can fold roles together, but keep the writer of each artifact unique.

| role | kind | stages | reads | writes (sole writer) | tools it needs |
|---|---|---|---|---|---|
| director | human | all gates | everything | `brief.json` gates, final yes on each plan | none |
| editor of record | human | 8, 9, 11 (listen), 15 | plans | the grade, the render, the listen notes | the editing and render tools |
| orchestrator | agent (main thread) | 0 to 15 | all artifacts | `RUN-LEDGER.md`, `brief.json` (non-gate fields), stage hand-offs | Read, Write, Bash, Agent |
| transcript-analyst | agent | 1 | audio, raw transcript, research sheet | `words.json`, `words.raw.json`, `research.md`, `ingest-log.md` | Read, Write, Bash |
| story-editor | agent | 2, 3 | `words.json`, `research.md`, `brief.json` | `harvest.md`, then `story-plan.json` after the director chooses | Read, Write, Bash |
| cut-planner | agent | 4, 12 | `story-plan.json`, `words.json` | `cut-plan.json` | Read, Write, Bash |
| broll-researcher | agent | 5 | `cut-plan.json`, guest assets | `broll-plan.json`, pick-up list | Read, Write, Bash, web tools if the brief allows |
| caption-designer | agent | 6 | `cut-plan.json`, `words.json`, `broll-plan.json` | caption part of `overlays.json` | Read, Write, Bash |
| graphics-designer | agent | 6 | `cut-plan.json`, `broll-plan.json`, `components/` | graphics part of `overlays.json` (via a merge request to the caption-designer) | Read, Write, Bash |
| sound-designer | agent | 7 | `cut-plan.json`, `story-plan.json` | `sound-plan.json` | Read, Write, Bash |
| colour-advisor | agent | 8 | `cut-plan.json`, stills, `measure` output | `colour-notes.md`, before and after stills | Read, Write, Bash |
| qa-gate | agent | 10, 12 | the render, all plans | `qa-report.json` (machine part) | Read, Write, Bash |
| independent-reviewer (two instances) | agent | 11 | the render or frames, the rules | findings inside `qa-report.json` (via the qa-gate) | Read, Bash |
| packaging-strategist | agent | 13 | `story-plan.json`, `brief.json`, `research.md`, `cut-plan.json` | `packaging.md` | Read, Write |
| shorts-adapter | agent | 14 | locked trailer or episode body, `words.json`, `story-plan.json`, `cut-plan.json` | `variants/short-*.json`, `variants/clip-*.json`, `variants/vertical-trailer.json` | Read, Write, Bash |
| carousel-designer | agent | 14 | `story-plan.json`, `words.json`, guest assets | `variants/carousel-*.json` | Read, Write |
| evidence-auditor | agent | 3, 6, 11 | any plan or report | audit notes | Read, Bash |
| completeness-auditor | agent | before G2, G4, G5 | project folder | audit notes | Read, Bash |
| leak-and-licence-auditor | agent | before G3, G5 | project folder, deliverables | audit notes | Read, Bash |

Notes on the table.

- The orchestrator runs as the main thread, not as a subagent. A Claude Code subagent cannot spawn other subagents, so the dispatcher must be the session itself (`claude --agent orchestrator`; see [agents/README.md](../agents/README.md)).
- "Writes (sole writer)" means no other role edits that file. A reviewer who finds a fault files a finding; the file's writer fixes it (stage 12).
- Assembly and render (stage 9) have no agent role. They are mechanical and belong to the editor of record, who works from the plans, with the orchestrator running the project's own render scripts. An agent never drives an editing application unless the director set up a scripted render.
- The three auditors are separate from the authors on purpose. An author's own check is not an audit.

## 3. Artifacts and the flow

### 3.1 The artifact set

| file | schema | produced at | consumed by |
|---|---|---|---|
| `brief.json` | [brief](schemas/brief.json) | 0 | everything; gates G0 to G5 live here |
| `sources/` and `ingest-log.md` | none | 1 | 1, 4, 9 |
| `words.raw.json`, `words.json` | [words](schemas/words.json) | 1 | 2, 4, 6 |
| `research.md` | none (front matter) | 1 | 2, 5, 13 |
| `harvest.md` (and `harvest.json` when `tools/harvest_quotes.py` was run) | none | 2 | the director |
| `story-plan.json` | [story-plan](schemas/story-plan.json) | 3 | 4, 5, 7, 13, 14 |
| `cut-plan.json` | [cut-plan](schemas/cut-plan.json) | 4 | 5 to 9, 10 |
| `broll-plan.json` | [broll-plan](schemas/broll-plan.json) | 5 | 6, 8, 9 |
| `overlays.json` | [overlays](schemas/overlays.json) (equals the format read by `qa/check_design.py`) | 6 | 9, 10 |
| `sound-plan.json` | [sound-plan](schemas/sound-plan.json) | 7 | 9, 10 |
| `colour-notes.md` | none | 8 | 9 |
| `coverage.json`, `COVERAGE.md`, `coverage_decisions.json`, `registry.pinned.json` | [coverage](schemas/coverage.json), [coverage_decisions](schemas/coverage_decisions.json) | 6 to 8 | G2 |
| `qa-report.json` | [qa-report](schemas/qa-report.json) | 10 to 12 | G4 |
| `packaging.md` | none | 13 | G5 |
| `variants/short-*.json`, `clip-*.json`, `carousel-*.json`, `vertical-trailer.json` (one file per variant) | [variants](schemas/variants.json) | 14 | G5 |
| `RUN-LEDGER.md` | none | all | all |

Worked examples of every schema are in [process/examples/](examples/brief.json). They describe one fictional guest and a 24.6 s excerpt, and they pass every check in this document. `python3 process/validate.py` checks each of the 11 pairs, runs `qa/check_design.py` on the overlays, runs the coverage gate, and proves the validator catches broken input. On a real project, `python3 process/validate.py <project>` checks every artefact that exists and reports the ones whose stage has not run yet as SKIPPED (not a failure, so it is safe to run after every stage); an artefact that exists but is invalid still fails, and `--require-all` makes a missing artefact a failure (use it before G5).

### 3.2 The flow

```mermaid
flowchart TD
  B[0 brief.json] -->|G0| I[1 words.json, research.md]
  I --> H[2 harvest.md]
  H --> S[3 story-plan.json]
  S -->|G1| C[4 cut-plan.json]
  C --> R[5 broll-plan.json]
  C --> SO[7 sound-plan.json]
  R --> O[6 overlays.json]
  C --> O
  R --> CO[8 colour-notes.md]
  O --> CV{coverage.py check}
  SO --> CV
  CO --> CV
  R --> CV
  CV -->|G2| P{G3 pre-render}
  P -->|G3| RN[9 assemble and render]
  RN --> M[10 machine QA]
  M --> V[11 two independent reviews and a human listen]
  V --> F[12 fix loop]
  F -->|G4| K[13 packaging.md]
  S -.-> K
  F --> VA[14 variants]
  K -->|G5| X[15 export, delivery, archive, lessons]
  VA --> X
```

Reading the picture: the dialogue (stage 4) is the spine. Stages 5 to 8 plan on top of it and can run side by side. Their plans meet at the coverage gate (G2). Packaging (13) can start as soon as the story plan is signed (G1), because the title and thumbnail angle are set by the story (R-STO-21, R-ROL-04). Variants (14) split: clips and shorts come from the episode body and can run early; a 9:16 version of the trailer needs the picture lock.

A plain-text version for terminals:

```
brief -G0-> transcript -> harvest -> story-plan -G1-> cut-plan --+--> broll-plan --+--> overlays --+
                                                                 |                |              |
                                                                 +--> sound-plan -+--> colour ---+--> coverage -G2-> render approval -G3->
                                                                                                    render -> machine QA -> 2 reviews + listen
                                                                                                    -> fix loop -G4-> packaging, variants -G5-> deliver, archive
```

### 3.3 Project folder

```
<project>/
  brief.json  RUN-LEDGER.md
  sources/            read-only: camera files, audio, guest assets, research sheet
  work/               proxies, contact sheets, previews (light renders only until G3)
  words.raw.json  words.json  research.md  ingest-log.md  harvest.md
  story-plan.json  cut-plan.json  broll-plan.json  overlays.json  sound-plan.json
  colour-notes.md  packaging.md
  registry.pinned.json  coverage.json  COVERAGE.md  coverage_decisions.json
  qa-report.json
  variants/
  out/                heavy renders, only after G3
  archive/            frozen at stage 15, with a hash manifest
```

Rules for the folder: `sources/` is read-only. Nothing under `out/` is overwritten; a new render gets a new build name. Nothing is deleted without the director's yes, and the orchestrator lists exact paths and sizes first.

## 4. The six gates

A gate is a point where a human says yes in writing. The orchestrator records the answer in `brief.json` under `gates` (status, by, at, note) and in the ledger. An agent never approves a gate.

| gate | after stage | what must be true | what it unlocks |
|---|---|---|---|
| **G0 Brief** | 0 | `brief.json` validates; era, fps, master size, palette mode, guest type, approver, tier C opt-ins and AI policy are filled; sources exist; rights are noted | spending on ingest and transcription |
| **G1 Story plan** | 3 | the director attests `director_read_transcript: true`; three hook candidates exist; the director chose one (`chosen_by: director`); the ident, value and withheld item, low point, loops and final loop are set; the evidence-auditor passed the claims | all cutting |
| **G2 Coverage** | 6, 7, 8 | `python3 qa/coverage.py check <project>` exits 0 (every registered component, every shot and every sound, colour, packaging and variant row decided USE or SKIP with a code, SKIP only with a code and a reason); `check_design.py --strict` has 0 FAIL; `process/validate.py <project>` passes; the completeness-auditor passed; the director has read `COVERAGE.md` | the render approval |
| **G3 Pre-render** | after G2 | the director approves a one-page render ticket: scope, resolution, frame rate, length, the build name, the licence audit; the leak-and-licence-auditor passed | every heavy render |
| **G4 Final QA** | 12 | `qa-report.json` verdict is `go` or `conditional` with every BLOCKER and MAJOR closed or waived by the director in writing; two independent reviews filed; a person has done the listen pass | packaging lock, variants, delivery |
| **G5 Delivery** | 14 and 15 (signed at step 6 of stage 15, after the variants and the export checks) | the release package is complete; the private-link check is done; the leak-and-licence-auditor passed on the deliverables; the director picked the release slot | upload and archive |

Heavy and light. **Light** (allowed before G3): proxies at 960 x 540 or smaller, contact sheets, single stills, one-component previews, audio loudness analysis, any script. **Heavy** (blocked before G3): any render of the full sequence at master size, any export of the whole trailer at final quality, any batch of more than a few minutes of machine time or more than about 1 GB of output. These cut-offs are a craft default (tier C); the director can move them in the brief.

## 5. Stop and ask

An agent stops and returns an `OPEN` question to the orchestrator, which asks the director, in these cases. Do not guess and carry on.

1. A brief field is blank or contradicts another (era against length target, fps against source).
2. The era is unclear. A 2022 look and a 2024-26 look do not mix (R-FMT-02, R-TRL-02).
3. The guest has sensitive topics (grief, health, crime). Moments of vulnerability need a human decision on length and tone (R-QA-10, R-QA-11, R-CUT-29).
4. A splice would join words from different answers and the meaning could shift (R-TRL-62, R-TRL-63).
5. A tier C feature would help and the brief has no opt-in for it (coverage code e).
6. A licence status is unknown or `needs-clearance` on anything that will ship.
7. A rule conflict between two sources, or between a rule and the director's taste. Report both with tiers; the director decides.
8. A machine check fails and the reason is not obvious. A FAIL is a prompt to look, not a verdict (R-QA-02; [16](../docs/16-qa-checklist.md) step 3).
9. The plan would use AI footage, an AI voice or an AI-written line outside `ai_policy`.
10. A heavy render is wanted before G3.
11. Anything would edit a component, the rule ledger or the design tokens.
12. A finding re-opens twice in the fix loop (stage 12).
13. A deadline is at risk (R-ROL-05, R-QA-16).
14. A guest, manager or another team asks for an early preview (R-ROL-08, R-QA-22).
15. Any action that moves, renames or deletes files outside the agent's own work folder.

## 6. Never do

1. Never auto-grade colour. Measure, report, wait for a yes ([11](../docs/11-colour-and-look.md)).
2. Never change what a guest meant (R-QA-09, R-TRL-63).
3. Never ship a rule from an outside rebuild as DOAC fact. Outside rebuilds (tutorials, third-party templates) are tier C scaffolding at best.
4. Never exceed what the evidence tier supports. A tier C rule is not a requirement; a tier B rule rests on one witness.
5. Never let an agent choose the hook or write the trailer (R-STO-02, R-TOOL-04, R-QA-17).
6. Never claim to have heard audio. Say `measured`, `read` or `heard by a person`.
7. Never render heavy before G3.
8. Never show the trailer to the guest before release (R-ROL-08, R-QA-22).
9. Never edit `sources/`.
10. Never write to a file you do not own.
11. Never strip every silence from the body (R-ING-10).
12. Never drop in raw stock (R-BRL-14, R-QA-15) or a bare still (R-BRL-09).
13. Never put text over the eyes, mouth or face (R-CAP-08).
14. Never use DOAC screenshots, logo or name on your own work. Cite a reference as "Reference frame: <source id> at <time>".
15. Never ship a font file. Use only the open-licence set in `design/tokens.json` (Inter, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue).
16. Never name a paid asset library. Say "a licensed music library" or "a licensed footage library".
17. Never invent a number. Every figure comes from a tool's output or a rule id.
18. Never mark a gate approved on the director's behalf.
19. Never leave private paths, personal names, keys or account details in an artifact, a description, a file name or file metadata.
20. Never SKIP a coverage row without a code and a reason; never write the quote for code a without searching.
21. Never import outside numeric rules into a DOAC cut: the trailer-length caps and statement counts from outside guides fail the measured trailers (R-QA-18).

## 7. How agents report evidence

Every agent's final message ends with the same block. The orchestrator copies the first two lines into the ledger.

```
RESULT: <path of the artifact written, or "none">
TIER: <lowest tier the result depends on: A, B or C>
CLAIMS:
- <claim> | <rule id or "no rule"> | <A|B|C> | <basis> | <how known: measured tool=value / read file:line / inferred>
OPEN:
- <question for the director, or "none">
NOT DONE:
- <anything skipped and why>
```

Basis labels are exactly: Measured, Insider (single witness), Outside analysis, Outside rebuild, Reader inference, Craft default.

Rules for the claims block.

- **Cite, do not recall.** Open `reference/rules.json` or `reference/RULE-INDEX.md` for the rule text and tier. Do not quote a tier from memory. `python3 qa/check_repo.py` reports unknown rule ids.
- **A result is as strong as its weakest dependency.** If the plan depends on one tier C rule, the result's TIER is C, and the C items are listed.
- **Measured means a tool printed it.** Give the tool and the value ("`process/cutstats.py`: median 0.98 s"). A number an agent worked out by eye is "Reader inference".
- **Conflicts are reported, not resolved.** When the ledger and a chapter disagree, report both and ask.
- **No tier upgrade by repetition.** Five outside tutorials that agree are still outside rebuilds.
- **Reference frames, not pictures.** Point at "Reference frame: <source id> at <time>". Never paste or describe a DOAC screenshot as an attachment.
- **No claim about a thing the agent did not look at.** If the agent did not open the frame, it says so.

The evidence-auditor spot-checks these blocks at G1 and G4 against the ledger: the rule id exists, the tier matches, the basis label is legal, no outside-rebuild claim is stated as DOAC fact, no number is untraced.

## 8. The stages

Every stage uses the same fields: purpose, who, inputs, steps, outputs, gate, exit checks, rules, chapters, failure modes. A time budget is a craft default tied to the insider's pace of about 2.5 days per trailer with two days of production passes and a spare half day for review (R-ROL-01, tier B); the split between stages below is tier C.

| stage | name | who | gate after | rough share of the 2.5 days |
|---|---|---|---|---|
| 0 | Intake and brief | orchestrator, director | G0 | 3% |
| 1 | Ingest and prep | transcript-analyst | none | 7% |
| 2 | Read and harvest | story-editor, director | none | 15% |
| 3 | Pick the template | story-editor, director | G1 | 5% |
| 4 | Dialogue foundation | cut-planner | dialogue lock | 20% |
| 5 | B-roll and archive plan | broll-researcher | none | 8% |
| 6 | Captions and graphics plan | caption-designer, graphics-designer | none | 8% |
| 7 | Sound plan | sound-designer | none | 5% |
| 8 | Colour and look | colour-advisor, editor | G2 (with 5 to 7) | 5% |
| 9 | Assemble and render | editor, orchestrator | G3 before it | 10% |
| 10 | Machine QA | qa-gate | none | 2% |
| 11 | Review passes | two reviewers, a human listen | none | 4% |
| 12 | Fix loop | owners, qa-gate | G4 | 8% |
| 13 | Packaging | packaging-strategist | none | parallel |
| 14 | Variants | shorts-adapter, carousel-designer | G5 (with 13, 15) | parallel |
| 15 | Export, delivery, archive, lessons | editor, orchestrator | G5 | spare half day |

### Stage 0. Intake and brief

**Purpose.** Fix what is being made, in what look, for whom, by when, and who says yes. Everything downstream reads this file.

**Who.** Orchestrator drafts; the director answers and signs.

**Inputs.** The director's request, the source inventory, the release date.

**Steps.**
1. Choose the product: `trailer`, `opening-block`, `full-episode`, `clip`, `short`, `carousel` or `package`. A trailer, a Clips-channel clip and a vertical short are three different products with different grammars (R-CLP-01, R-FMT-10).
2. Choose the era. `current` (2024-26 look) or `legacy` (2022 look: 7.3 s bumper, 57-60 s trailer, no captions; R-FMT-02, R-TRL-02). The two do not mix. `qa/doac_qa.py --mode legacy` fails a current-era trailer on length.
3. Set the frame rate: 24, 25 or 30; match the source (R-ING-01, tier A: UK-origin sources are 25). All three pass the QA script. Set the master: 3840 x 2160 for current work, 1080p for a legacy match (R-ING-02, tier A). Set a 9:16 vertical only if wanted (R-DEL-08, tier C).
4. Set the length target. Current trailer: 95 to 140 s is the hard QA band, 100 to 135 s the measured spread (R-TRL-01, tier A; measured 99.6 to 135.4 s). A 2024 look runs about 90 s (R-TRL-03, tier B). Do not shorten for a long episode (R-TRL-04); the trailer is about 1 to 2.3 percent of the episode runtime (R-FMT-03).
5. Choose the palette mode: `restrained` (white, one red shade, host amber) for a heavy topic, `broad` for a lighter one (R-CAP-29, tier C).
6. Classify the guest: celebrity or life story, expert with a method, expert with several topics, issue or news, performer, unknown guest, head of state (the table in stage 3). Note sensitive topics.
7. Name one approver. A single yes per cut is a craft default (R-ROL-06 describes the insider's chain; one approver is our reading).
8. List the tier C features the director opts in to, by coverage row id (for example `variant:carousel`). Empty means none.
9. Write the AI policy: `agents_choose_story` is always false (R-STO-02); `ai_footage` and `ai_voice` default to none (R-BRL-20, R-SND-26 allow limited use; the director must say so).
10. Set the dates: lock date counted back from release; a main episode releases on a Monday or Thursday about 08:00 UK (R-FMT-04, R-PKG-28, tier A). Set a deadline for every decision (R-ROL-05, R-QA-16).
11. Ask the questions from section 5 that apply. Open `RUN-LEDGER.md`.

**Outputs.** `brief.json` ([schema](schemas/brief.json), [example](examples/brief.json)); `RUN-LEDGER.md`.

**Gate.** G0. The director approves in chat; the orchestrator writes `gates.G0`.

**Exit checks.** `python3 process/validate.py <project>` passes the brief; `approver` is a name; `fps` and `master` are set; every source path exists.

**Rules.** R-FMT-02, R-FMT-03, R-FMT-04, R-ING-01, R-ING-02, R-TRL-01 to R-TRL-04, R-ROL-01, R-ROL-05, R-ROL-06, R-ROL-08, R-QA-16, R-QA-18.

**Chapters.** [01 Format overview](../docs/01-format-overview.md), [02 Roles and workflow](../docs/02-roles-workflow.md). Playbook: [production-process](../playbooks/production-process.md).

**Failure modes.** Era and length target disagree (a 2024-26 trailer set to 60 s). An outside numeric rule is pasted into the brief as a requirement (R-QA-18). Sensitive topics are not flagged, so a vulnerable answer gets trimmed for pace (R-QA-10). No named approver, so two people give two answers.

### Stage 1. Ingest and prep

**Purpose.** Turn recordings into things an agent can read: a word-level transcript with speaker labels, a research sheet, proxies and a camera map. Read everything; remove nothing.

**Who.** transcript-analyst.

**Inputs.** Camera and audio files, the guest research sheet (R-ROL-09), guest-supplied photos and clips.

**Steps.**
1. Set the sequence rate to the source (R-ING-01). Plan the UHD master (R-ING-02).
2. Sync multicam by timecode or waveform before any cutting; make proxies at 960 x 540 or smaller if 2160p files will not play in real time (craft defaults, tier C, [03](../docs/03-inputs-and-ingest.md) step 11). Never apply noise reduction at ingest.
3. Transcribe with word timing and speaker labels using whatever service the director chose. Keep the engine's own output under `sources/`. Normalise it with `python3 tools/transcript_tools.py <engine output> words.raw.json` (it accepts AssemblyAI JSON, Whisper verbose JSON and SRT; Whisper output carries no speaker labels, so every word comes out as one speaker and you need a diarisation pass or a manual host and guest split before the `--roles` mapping can work). `words.raw.json` is the plain `{text, start, end, speaker}` format that `tools/harvest_quotes.py` reads; `words.json` is the process-schema file (ids, `t0`, `t1`, speaker table) that every later stage points into. Convert one into the other with `python3 process/words_convert.py words.raw.json words.json --fps 25 --roles S0=guest,S1=host --check "<proper nouns and numbers>"`. Both are scripts, not agent work.
4. Flag for a human listen every proper noun, number, brand and low-confidence word (`check: true`, `conf` under about 0.9). A wrong name in a caption is the most visible fault in a trailer.
5. Normalise the research sheet into `research.md`: the guest's most-watched moments, topics, family, school, favourite music, props and mementos (R-ROL-09, R-STO-19).
6. Map the coverage: at least ten coverage positions in a studio episode, host listening and reaction coverage as a first-class angle (R-ING-03, R-ING-04, R-CUT-08). Write what exists and what is missing in `ingest-log.md`.
7. Build trailer selects in a second sequence; leave the original timeline untouched (R-ING-06). Use a de-fluffed cut only as a selects tool (R-ING-07). Do not remove all silences (R-ING-10, tier A).
8. Collect the guest's own photos and clips (R-ING-08, R-BRL-07).

**Outputs.** `words.raw.json`, `words.json` ([schema](schemas/words.json), [example](examples/words.json)), `research.md`, `ingest-log.md`.

**Gate.** None.

**Exit checks.** `words.json` validates; every speaker has a role; `complete: true`; spot-check three words by listening: one at the start, one in the middle, one at the end, each within one frame of the audio. Names flagged.

**Rules.** R-ING-01 to R-ING-10, R-ROL-09, R-STO-19.

**Chapters.** [03 Inputs and ingest](../docs/03-inputs-and-ingest.md).

**Failure modes.** Transcript timing drifts (the engine's clock is off from the camera's). Speaker labels swap halfway. A "cleaned" transcript silently drops fillers or repeats, so a quote no longer matches the audio. A blanket silence removal flattens the guest's pauses, which the body keeps (R-CUT-34). Proxies of the wrong rate break word-onset cuts later.

### Stage 2. Read the whole transcript and harvest

**Purpose.** Find the story. A person reads all of it; the agent makes the reading faster and the notes tidier.

**Who.** story-editor, with the director reading in parallel.

**Inputs.** `words.json`, `research.md`, `brief.json`.

**Steps.**
1. **The director reads the entire transcript** before any thesis, template or clip (R-STO-01, R-ING-05, tier B). If the clock is short, cut thumbnail testing, never the reading (R-ROL-04).
2. Run `python3 tools/harvest_quotes.py words.raw.json --top 12 --md harvest-raw.md` for ranked candidate windows (the script reads `words.raw.json`; it also accepts the schema-format `words.json`, and `tools/sample/words.sample.json` is a tiny fictional file to try it on). This is a finder, not a chooser; it ranks windows by a transparent score.
3. The story-editor reads all of `words.json` in chunks and writes `harvest.md`, which holds:
   - **Three hook candidates**, each typed from the measured menu (universal rule, thesis in one word, contrarian claim, exclusive confession, participation demo, authority intro, first question; R-TRL-10, R-TRL-11), with word ids, timecodes, why it surprises, and the Jenny test. Hooks that open on the guest's fame alone are rejected (R-STO-03, R-TRL-12).
   - **The Jenny test** for each candidate and each selected line: a fictional ordinary viewer on a normal 9-to-5. What does she gain? If the answer is only the guest's success, rebuild (R-STO-03, R-STO-05).
   - **The moment of value** and the item to withhold: one thing a viewer who never watches could keep (R-STO-10, R-TRL-26); the form (aphorism, named concept, numbered list, technique demo; R-TRL-27); plan it at about 25 to 45 s (R-STO-12); give two or three points and hide at least one (R-TRL-28); keep it concrete, a specific number reads as true (R-STO-11).
   - **The low point and the lift:** the low sits between 34 and 84 percent of the trailer; colour-code it; follow with contrast (R-TRL-35 to R-TRL-37); no single emotion for more than about 26 s (R-TRL-38).
   - **Loops:** two or more unpaid promises; the last is the biggest (R-TRL-58, R-TRL-50); do not answer the headline question (R-TRL-30); not every beat a cliffhanger (R-TRL-51).
   - **The final loop** and its cut type (mid-clause, complete host question with the guest listening, host invitation; R-TRL-49).
   - **The three hats**, one at a time: story (top hat), marketing (baseball cap), data (hard hat) (R-STO-17). The data topic is pulled into the storyline with a bridge, never inserted lazily (R-STO-15, R-STO-16).
   - **Meaning risks:** lines that could be misread if trimmed (R-TRL-63, R-QA-09), and anything that would be harsher than the guest deserves (R-TRL-64, R-QA-11).
   - **Thesis and framing question** (craft default, tier C): the sentence the episode gives a viewer, and the biggest question it leaves.
4. For a long transcript, split across several story-editor runs by section; one run merges. The merge does not rank; it lists.

**Outputs.** `harvest.md` (candidate lists only, no choice made), and `harvest.json` beside it if `tools/harvest_quotes.py` ranked the windows first. Nothing is chosen yet.

**Gate.** None here. The attestation that the director read the whole transcript is signed at G1.

**Exit checks.** Three candidates with word ids that exist in `words.json`; every candidate has a Jenny line; the withheld item is named; every time-range quoted is a real range in the transcript (the orchestrator spot-checks three with `grep`).

**Rules.** R-STO-01 to R-STO-05, R-STO-10 to R-STO-17, R-TRL-10 to R-TRL-14, R-TRL-26 to R-TRL-30, R-TRL-35 to R-TRL-38, R-TRL-49 to R-TRL-51, R-TRL-58, R-TRL-63, R-TRL-64, R-QA-09, R-QA-11.

**Chapters.** [04 Pre-edit story work](../docs/04-pre-edit-story-work.md), [05 The cold-open trailer](../docs/05-cold-open-trailer.md). Playbook: [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), [trailer-16x9](../playbooks/trailer-16x9.md).

**Failure modes.** The agent presents one hook as the answer instead of three candidates. The agent reads a summary and quotes a line that is not in the transcript. The hook leads with fame. Value is placed in the first 10 s. The withheld item is the weakest one, not the strongest. The data hat is worn alone and the cut reads like a keyword list. Outside rules ("best value first", odd list lengths, 7 to 13 statements) enter as if DOAC used them (R-TRL-31, R-TRL-32, R-TRL-43 are tier C).

### Stage 3. Pick the template from the decision tables

**Purpose.** Choose the story shape, the ident, and the value form from tables, then lock the plan.

**Who.** story-editor prepares; the director chooses; the evidence-auditor checks the claims.

**Inputs.** `harvest.md`, `brief.json`.

**Steps.**
1. Choose by guest type (craft summary of [04](../docs/04-pre-edit-story-work.md) Decision points; rules in the last column):

| guest | template (schema value) | hook type | emotion and notes | rules |
|---|---|---|---|---|
| celebrity or life story | `journey-arc` | universal rule or exclusive confession, not the CV | low point, rise, cost, last unpaid question; centre the climb and the comedown, not the success | R-STO-05, R-STO-06, R-STO-14, R-TRL-10 |
| expert with a method | `problem-cost-solution` or `risk-repercussions-action` | contrarian claim or thesis | withhold the solution; repeat the pattern once or twice with a change of music and tone | R-STO-07, R-TRL-55, R-SND-19 |
| expert with several topics | `lesson-and-cliffhanger` | contrarian question to the viewer | alternate lesson and cliffhanger; framework with the last item withheld | R-STO-08, R-STO-10, R-STO-15 to R-STO-17 |
| issue or news (grim) | `chronological-news` or `problem-cost-solution` | first interview question and a human admission | do not end positive; image under each fact | R-STO-07, R-STO-09, R-TRL-61 |
| performer or demonstrator | `demo-and-payoff` | participation hook, paid off inside the hook | teachable promise; name late | R-STO-04, R-TRL-14, R-TRL-18 |
| unknown guest | `thesis-and-framework` | claim with credential | credibility in the hook words | R-STO-24, R-TRL-23 |
| head of state | `chronological-news` | the first question | name at 0.0, no hook line, chronology (a different format) | R-TRL-19, R-TRL-61 |

2. Choose the ident by hook type (R-TRL-17, R-TRL-18, R-TRL-19, tier A and B): a claim or thesis hook names the guest at 11 to 24 s; a value or demo hook names the guest at 36 to 41 s; a chronological news interview puts the name strap on at 0.0 (the one case with a lower third; R-GFX-08, R-TRL-25). The ident comes before the long story, not after it (R-TRL-24). Build it as one voice-over line per claim, each with its own proof shot, over 10 to 12 s (R-TRL-20), with the host or announcer saying the name as the card lands within 2 s (R-TRL-21) and an audio hit after a drop in level (R-TRL-22). Hold a single name card 1.4 to 3.7 s (R-GFX-09).
3. Resolve conflicts with the table in [04](../docs/04-pre-edit-story-work.md): a lazy data insertion loses to the story hat (R-STO-16); a very famous guest still opens on something usable and the fame arrives at the ident (R-STO-04); outside "best value first" is not DOAC's rule (R-TRL-31).
4. Choose the emotion and genre first, per goal and guest (R-STO-09, R-STO-20, R-TRL-41); a genre flip on one word is allowed (R-TRL-42).
5. Check the packaging promise: the title or thumbnail promise must be paid off in the trailer (R-STO-21, R-PKG-01), and the thumbnail line is never the trailer's first line (R-PKG-09, tier A).
6. The story-editor writes `story-plan.json` from the director's choices, in the director's words. `chosen_by` is always `director`.
7. The evidence-auditor checks the `claims` block against the ledger.
8. The director attests `director_read_transcript: true` and signs.

**Outputs.** `story-plan.json` ([schema](schemas/story-plan.json), [example](examples/story-plan.json)).

**Gate.** **G1.**

**Exit checks.** Validates; `hook_candidates` has at least three; `chosen_by` is `director`; `low_point.at_pct` is 34 to 84; at least two `loops`; `final_loop.cut_type` set; the withheld item is named and sits after the value; the evidence-auditor passed.

**Rules.** R-STO-02, R-STO-04 to R-STO-09, R-STO-20, R-STO-21, R-TRL-17 to R-TRL-25, R-TRL-41, R-TRL-42, R-TRL-48 to R-TRL-51, R-PKG-09, R-GFX-08, R-GFX-09, R-QA-17.

**Chapters.** [04](../docs/04-pre-edit-story-work.md), [05](../docs/05-cold-open-trailer.md), [14 Thumbnails, titles and packaging](../docs/14-thumbnails-titles-packaging.md).

**Failure modes.** The agent fills `chosen_hook` itself. The template is picked for taste and does not fit the guest (a grim topic closed on a hopeful note, R-STO-09). The ident is placed at 40 s after a claim hook. The packaging promise is never paid off, or it is the first line verbatim. A 2022 finished-statement ending is used in a 2024-26 trailer (R-TRL-57; current endings are open loops, R-TRL-48).

### Stage 4. Dialogue foundation

**Purpose.** Build the spine: the guest's words, cut into thoughts, re-angled, covered where joined, and locked. All other layers sit on this.

**Who.** cut-planner.

**Inputs.** `story-plan.json`, `words.json`, `ingest-log.md`.

**Steps.**
1. Build with **thoughts of 15 to 50 s, re-angled across 3 to 11 cuts**, not strings of 3 to 10 s sound-bites (R-TRL-33, tier A). Inside a thought change framing every 1.1 to 2.5 s on average and let no framing run over about 4 s (R-CUT-07, tier A).
2. Open with the guest in the chair, speaking, face and voice in frame 1 (R-TRL-05, R-TRL-06, R-STO-23); put the hook's words on screen from the first second (R-TRL-09).
3. Pace the whole: 5 to 9 shots per 10 s, mean 1.1 to 1.9 s, median 1.0 to 1.4 s (R-CUT-01); densest cutting (11 to 15 cuts per 10 s) in the proof, ident or success montage (R-CUT-03); slow to 0 to 3 cuts per 10 s after the peak and for the ending (R-CUT-05, R-TRL-40). Do not aim for equal lengths; 16 to 37 percent of shots are 0.5 s or less and a few run 4 to 9 s (R-CUT-02). Hold a single shot 4.6 to 10.5 s only for a weighty answer, grief beat, reaction or hidden item (R-CUT-06).
4. Cut on a word onset: the new shot starts on the first frame of its first word (R-CUT-19). Overlap sound and picture at speaker changes so one voice runs over the next picture (R-CUT-18).
5. Host reactions: silent, 0.9 to 2 s, laid over the guest's continuing audio (R-CUT-10); the first host shot falls 2.4 to 8.3 s in (R-CUT-11); frequency follows guest type (R-CUT-12); choose a reaction that stands in for the viewer (R-CUT-13), cut to it right after a joke, shock or reveal (R-CUT-14), pick it for how it plays not for when it happened (R-CUT-15), carry the guest's words on it (R-CUT-16). Mix: guest on camera 30 to 52 percent, host 5 to 21 percent, the rest B-roll, archive and cards (R-CUT-09).
6. Every silence is a designed beat of 0.5 to 3 s that carries a picture event (R-CUT-21). Remove incidental pauses between words (R-CUT-20). Punch in on one emphatic word for 0.5 to 0.7 s at most (R-CUT-22). Treat a 1.0 to 1.3x crop as an angle change (R-CUT-23).
7. Build a line from words of different answers only to fix flow, and cover the splice with a black card of about 0.9 s and a sub-bass hit (R-CUT-28, R-TRL-16, R-TRL-62). Record a `meaning_check` for every thought and every splice: replay the full answer and confirm the meaning is unchanged (R-TRL-63, R-QA-09). An agent cannot hear; the check is "read in the transcript, flagged for a human listen" until a person marks it done.
8. End: hold 2.75 to 3.6 s on the guest listening, uncaptioned, before the cut (R-TRL-52); black for 3 to 5 s, 1.4 s at least (R-TRL-54). The cut type is the one in the story plan.
9. Run `python3 process/cutstats.py <project>`. It prints pace, mix, host-shot timing, thought re-angling and word-onset alignment against these numbers. Fix or justify each WARN in the shot's `why` (R-QA-02).
10. Run `python3 qa/coverage.py stamp <project>` after the plan is final so downstream plans carry its hash.
11. **Dialogue lock.** The director agrees the dialogue; the ledger records it. A reopened dialogue marks every downstream plan stale (the `based_on` stamps no longer match, and `coverage.py check` fails with "stale").

**Outputs.** `cut-plan.json` ([schema](schemas/cut-plan.json), [example](examples/cut-plan.json)).

**Gate.** Dialogue lock (not numbered; recorded in the ledger).

**Exit checks.** Validates; no gaps or overlaps between shots; every `first_word` exists in `words.json`; every thought has `meaning_check.done`; every splice has a cover and a `meaning_check`; `cutstats.py` has no unexplained WARN; first frame is the guest.

**Rules.** R-TRL-05, R-TRL-06, R-TRL-09, R-TRL-16, R-TRL-33, R-TRL-40, R-TRL-52 to R-TRL-54, R-TRL-62, R-TRL-63, R-CUT-01 to R-CUT-23, R-CUT-28, R-QA-02, R-QA-09, R-QA-10, R-ROL-03.

**Chapters.** [06 Cutting grammar](../docs/06-cutting-grammar.md), [05](../docs/05-cold-open-trailer.md). Playbooks: [editing-process](../playbooks/editing-process.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md).

**Failure modes.** Strings of short sound-bites instead of long thoughts. Cuts that land between words. A splice joins two answers and flips meaning ("I would not" cut to "I would"). A host reaction that is a laugh at the wrong time. A one-camera plan whose "angle changes" are crops of one frame passes the eye but fools the shot detector; set `--thr 0.06` in stage 10 (R-QA-20). Counting shots on a raw detector for dark, dissolve-heavy sets (R-CUT-35).

### Stage 5. B-roll and archive plan

**Purpose.** Decide what pictures what. Every non-interview shot answers one question: which spoken word does this show?

**Who.** broll-researcher.

**Inputs.** `cut-plan.json`, `words.json`, the guest's own assets, `research.md`.

**Steps.**
1. For each B-roll or archive shot in the cut plan, write the tie: the word ids it pictures, the text, and the relation (person, number, place, object, event, document, claim, prop). If you cannot say which word it pictures, delete it (R-BRL-01 tier A, R-TRL-66 tier B).
2. Put B-roll on concrete nouns and metaphors; leave an aphorism or a confession on the face (R-BRL-02). Inside the hook, B-roll is allowed only after 1.6 to 2.6 s of guest face and only when it pictures the spoken word (R-TRL-07).
3. Budget: non-interview material 25 to 50 percent of the trailer, in two to four blocks (R-BRL-03). Size by job: flash montage 0.04 to 0.5 s per clip, credential proof 0.9 s and up, holds by need (R-BRL-04, R-GFX-43).
4. When a person, brand or event is named, show that thing in the same second (R-BRL-05). Prove a fact with its own picture: a place with a stamp or aerial, a number with the thing counted (R-BRL-06).
5. **Source order:** the guest's own material first (R-BRL-07), then real-world broadcast, stage and published clips as credibility proof (R-BRL-08, R-BRL-18), then footage you film for the episode (R-BRL-17), and stock last. Stock is never raw: justify it and add at least one treatment (R-BRL-14, R-QA-15, R-LOOK-18).
6. Never show a still bare: give it a frame, a vignette, a slow push or a blur-resolve (R-BRL-09, R-GFX-35). Archive video runs full frame for success and in a window with dust and gate marks for old or degraded footage (R-BRL-10, R-GFX-44). Drain colour for negative beats (R-BRL-12).
7. AI footage only if the brief allows: for story scenes the budget cannot film, about 10 s at most, disclosed, graded and animated to sit with real footage (R-BRL-20, R-BRL-21, R-LOOK-16, R-LOOK-17).
8. Log a licence status per item: `cleared`, `needs-clearance` or `not-needed`, with a source-log reference. Anything `needs-clearance` blocks G3.
9. List pick-ups (things to film: a prop, a hands shot) as `to-source` items.
10. Run `python3 qa/coverage.py stamp <project>`.

**Outputs.** `broll-plan.json` ([schema](schemas/broll-plan.json), [example](examples/broll-plan.json)), pick-up list.

**Gate.** None.

**Exit checks.** Validates; every item points to an existing shot; every item has a tie with word ids; share of non-interview time is 25 to 50 percent for a full plan (the budget block records it); no item has licence status unknown; no stock without a treatment.

**Rules.** R-BRL-01 to R-BRL-12, R-BRL-14, R-BRL-17, R-BRL-18, R-BRL-20, R-BRL-21, R-TRL-07, R-TRL-66, R-QA-15, R-LOOK-18, R-GFX-35, R-GFX-43, R-GFX-44.

**Chapters.** [09 B-roll, stills and archive](../docs/09-broll-stills-archive.md). Playbook: [broll-and-archive](../playbooks/broll-and-archive.md).

**Failure modes.** Decorative stock on an abstract line. A named person shown two seconds late. Bare stills. Broadcast clips with a visible logo and no clearance. An ungraded stock clip beside another ungraded stock clip. The plan reads fine but ties are to the wrong word because the agent matched by topic, not by id.

### Stage 6. Captions and graphics plan

**Purpose.** Turn the text and graphic decisions into one spec, `overlays.json`, built only from the component library and checked by a script before anyone renders.

**Who.** caption-designer owns the file; graphics-designer files a merge request for the non-caption items (cards, graphics, letterbox, name card).

**Inputs.** `cut-plan.json`, `words.json`, `broll-plan.json`, `components/registry.json`, `design/tokens.json`.

**Steps.**
1. Run `python3 qa/coverage.py init <project>`. It pins the component registry to `registry.pinned.json` (so the library cannot change under the plan), writes `coverage.json` and `COVERAGE.md`, and lists every row to decide. Re-run it whenever the cut plan changes.
2. Read the era rules before placing anything: no captions at all in the 2022 look (R-CAP-01); letterbox only for a Hollywood actor's hook or ident, never kept (R-GFX-27, R-GFX-30, R-LOOK-12); no name lower third in 2024-26 (R-GFX-08, R-TRL-25); bumper only in the legacy format (R-GFX-01, R-GFX-06).
3. Captions: burn them into guest talking-head stretches (R-CAP-04), covering 60 to 70 percent of the trailer's seconds for a standard guest-led trailer (R-CAP-02). Stacks of 1 to 4 lines (5 at most) of 2 to 4 words, beside the face, never over the eyes, mouth or face (R-CAP-07, R-CAP-08). Payload word 2 to 3 times the connectives, 1.7x at the low end (R-CAP-14). Speaker's words white with a soft drop shadow and no outline (R-CAP-24, R-CAP-30); the host's words amber (R-CAP-28); red on the one emotional or friction word of a stack, at most one or two red words per stack (R-CAP-26), and one red shade (one colour token, not one red word) for the whole episode (R-CAP-25); green only for hope (R-CAP-27). Build word by word on the audio, first word on the first frame of the shot (R-CAP-33, R-CAP-34). Remove the stack on the shot cut (R-CAP-38). No captions on pure B-roll, silent host reactions, fades (R-CAP-05). On a host reaction frame the stack carries the guest's words (R-CAP-06, R-CUT-16). During a voice-over ident, caption the VO words over the B-roll, one clip per clause (R-CAP-43).
4. Graphics: use no list or number card by default; carry numbers as large caption words (R-GFX-20); a designed graphic only where it pictures the spoken word (R-GFX-47); hard cuts by default, a transition only for emphasis (R-GFX-52); a black beat of 0.15 to 1.0 s is a cut (R-GFX-39); white flash 0.04 to 0.16 s at a name reveal or pivot (R-GFX-33).
5. Fonts: only the open-licence set in `design/tokens.json`. Never ship a font file.
6. Write `overlays.json` in the exact format `qa/check_design.py` reads: top level `fps`, `frame`, `era`, `mode`, `format`, `performer`, `shots` (copied from the cut plan) and `overlays` (id, component, start, end, props). Props must match `components/<name>/props.schema.json`. Every overlay has a one-line `why` (R-CAP-49, R-QA-02).
7. Run `python3 qa/check_design.py overlays.json --strict`. Fix every FAIL; read every WARN. It checks props against the component schema, runs each component's own checks (line count, words per line, red words, face clearance, missing `side` or `exitT`) and the era rules above.
8. Fill the coverage rows for the components and shots. Every registered component is USE or SKIP; built components default to USE and must appear in `overlays.json` at least once or be SKIPped with a code (code d if it is not built).
9. Run `python3 qa/coverage.py stamp <project>`.

**Outputs.** `overlays.json` ([schema](schemas/overlays.json), [example](examples/overlays.json)); the component and shot decisions in `coverage_decisions.json`.

**Gate.** None here; covered by G2.

**Exit checks.** `check_design.py --strict` prints 0 FAIL; the overlay shots list equals the cut plan's shots (validate.py checks this); every overlay has `why`; the captions do not overlap a face box (`python3 tools/overlays_to_captions.py overlays.json -o captions.json`, then `tools/caption_clear.py` on the render later; format and overlap rule in [captions-and-typography](../playbooks/captions-and-typography.md) Step 9).

**Rules.** R-CAP-01 to R-CAP-08, R-CAP-13 to R-CAP-14, R-CAP-24 to R-CAP-30, R-CAP-33 to R-CAP-38, R-CAP-43, R-CAP-49, R-GFX-01, R-GFX-06, R-GFX-08, R-GFX-20, R-GFX-27, R-GFX-30, R-GFX-33, R-GFX-39, R-GFX-47, R-GFX-52, R-LOOK-12, R-TRL-25, R-QA-02.

**Chapters.** [07 Captions and typography](../docs/07-captions-typography.md), [08 Graphics](../docs/08-graphics.md). Playbooks: [captions-and-typography](../playbooks/captions-and-typography.md), [graphics-and-components](../playbooks/graphics-and-components.md).

**Failure modes.** A stack crosses the face on a host shot. Two red shades in one episode. Captions stay up across a shot cut. A component that does not exist in the registry is invented in the file. The overlay's shot list drifts from the cut plan after a late trim. A component is "USE" by default but never placed. The caption copies one DOAC template literally; the ledger itself says the style keeps changing, copy the psychology (R-CAP-50, tier B).

### Stage 7. Sound plan

**Purpose.** Plan the music, the silences, the hits and the master, as a table of cues with levels, before anyone mixes.

**Who.** sound-designer. An agent cannot hear; every cue carries `heard_by`.

**Inputs.** `cut-plan.json`, `story-plan.json`.

**Steps.**
1. **Genre first** (thriller, rom-com, horror, conspiracy documentary, and so on) and copy its codes (R-SND-01, R-STO-20). Set the emotional target per guest (R-SND-04). Use licensed library music, not free stock (R-SND-03); say "a licensed music library" in the plan. The insider auditions 50 to 60 tracks inside the genre per trailer (R-SND-02); an agent can shortlist from catalogue metadata (genre, tempo, mood tags), and a person auditions. Record how many were auditioned.
2. Put music under the hook by default; keep a quiet confession hook dry until the name card (R-SND-06, R-TRL-15).
3. Plan the **near silence before the hit**: drop to -40 to -55 dBFS (R-TRL-39) for 0.2 to 2.7 s (R-SND-07 at the name pivot; R-TRL-39 gives 0.8 to 2.7 s before any hit or section change; [near silence, defined once](../docs/00-start-here.md#near-silence-defined-once)), then a **name hit** with a step of +15 to +25 dB (R-SND-07, R-TRL-22). Total digital silence sits only inside the black card's tail (R-SND-15).
4. Plan the ending: thin the mix so the last 2 to 9 s fall to -30 to -46 dBFS (R-SND-08); cut to black on a **sub-bass boom** whose first 0.25 s window reads about -15 dBFS (measured -11.7 to -22.7), built from energy under 150 Hz, decaying to -43 dBFS or lower within 3 to 4 s (R-SND-09, R-SND-10, R-TRL-53). Do not assume a boom: one 2025 opening has only a tail (R-SND-13). Hold black for 3 to 5 s, 1.4 s at least (R-TRL-54). The host's or ident's first sound arrives within 0.3 s of the black ending (R-SND-11).
5. Change the music and tone at each repeat of problem, cost, solution (R-SND-19). Fit the dialogue to the track, not the track to the dialogue (R-SND-18). Fall to near silence after a high-energy run for contrast (R-SND-22).
6. SFX are tier C: risers, hits and whooshes (R-SND-32 to R-SND-36). Plan them only if the brief opts in to the tier C row `sound:sfx`. No DOAC SFX or bed level was measured; the ledger's "-5 or -10 dB" is a gain change on the imported clip with the sign unverified, not a level under the dialogue (R-SND-34). If you plan levels, take the labelled craft-default mix in [SFX and music levels](../docs/10-sound.md#sfx-and-music-levels-what-is-known-what-is-not-and-a-starting-mix) (tier C, to be set by ear).
7. Dialogue chain only for raw audio: export dialogue, run a speech enhancer, then compress (R-SND-44, tier C). Pre-mixed interview audio takes no chain; the body stays dry (R-SND-42).
8. **Master:** about -15 LUFS integrated (range -14.8 to -15.9), LRA 4 to 8 (R-SND-37, R-SND-38, tier A); limiter ceiling about -1 dBTP as the safe craft default (R-SND-39, tier C; delivered true peaks measured -2.8 to +0.1; the QA hard check is -0.5 or lower). The trailer is about 1 LU hotter than the interview (R-SND-40).
9. Run `python3 qa/coverage.py stamp <project>`.

**Outputs.** `sound-plan.json` ([schema](schemas/sound-plan.json), [example](examples/sound-plan.json)).

**Gate.** None here; covered by G2. The human listen is stage 11.

**Exit checks.** Validates; every cue has a class from the nine sound classes, a time, a duration, a tier and `heard_by`; no cue is claimed as `heard_by: model` without the director accepting that as weaker evidence; the master block has a target and ceiling; the licence reference exists for the music.

**Rules.** R-SND-01 to R-SND-04, R-SND-06 to R-SND-11, R-SND-13, R-SND-15, R-SND-18, R-SND-19, R-SND-22, R-SND-32 to R-SND-44, R-TRL-15, R-TRL-22, R-TRL-39, R-TRL-53, R-TRL-54.

**Chapters.** [10 Sound and music](../docs/10-sound.md). Playbook: [sound-design-and-style](../playbooks/sound-design-and-style.md).

**Failure modes.** Music chosen before the genre and then fought. A drop to near silence that the mix does not actually reach (the numbers were planned, not measured; stage 10 measures). An assumed boom on a trailer that has none. Hits that are loud mid-range rather than low-frequency. A limiter at -0.1 dBTP that clips after the platform's lossy encode. Treating "heard by the model" as heard.

### Stage 8. Colour and look

**Purpose.** Give the episode its look by hand. Agents measure and report; people grade.

**Who.** colour-advisor reports. The editor of record grades. The director says yes to each change.

**Inputs.** `cut-plan.json`, `broll-plan.json`, stills pulled from the footage, `tools/measure.py` output.

**Steps.**
1. Measure, do not apply. Pull a still from each camera and each B-roll item. Report mean luma, skin and background brightness, and the gap between cameras with `tools/measure.py` or a still-based script. State the number and the tool.
2. Propose changes as rows in `colour-notes.md`: what was seen, the action, the tier, the rule. Every proposal ships with a **before and after** still. A metric gap is a report, not a fix; the grade is judged by eye, and a measured "improvement" the director dislikes is not applied.
3. The look steps (each is a coverage row `colour:*`; the director decides USE or SKIP with a code):
   - Grade each episode to its own set; no shared LUT (R-LOOK-02, tier A).
   - Low-key guest: the face is the brightest thing, background darker, warm skin (R-LOOK-01).
   - Vignette on interview shots and archive stills, heavier on the text side (R-LOOK-04).
   - Host message about 30 percent darker and warmer than the interview (R-LOOK-03, tier B).
   - Black and white or desaturation as the colour of the ident or low point; colour returns on the hopeful line (R-LOOK-06, R-GFX-40, R-TRL-35).
   - Broadcast and TV clips stay in native colour (R-LOOK-05, tier B).
   - Stock: one dominant tint per beat, never raw (R-LOOK-08, R-LOOK-18).
   - Archive: degraded-media treatment, chromatic offset on treated stills (R-LOOK-07, R-LOOK-09).
   - No grain on interview footage (R-LOOK-10).
   - One to three light leaks of about 0.4 s (R-LOOK-11).
   - One deliberate imperfection per hook (R-LOOK-13).
   - Real footage graded toward AI footage; AI footage animated (R-LOOK-16, R-LOOK-17, tier B).
   - `colour:report-before-after`: every change beyond the approved grade is sent as a before and after (the process's own rule; no tier).
4. Never auto-grade. The advisor does not write a LUT onto the timeline, does not batch-apply a "match" and does not re-grade after approval.
5. The editor applies approved changes by hand and notes them in `colour-notes.md`.

**Outputs.** `colour-notes.md` with before and after stills for every row.

**Gate.** Covered by G2.

**Exit checks.** Every `colour:*` row is decided; every USE row has a row in `colour-notes.md`; every proposal has before and after stills and a director yes or no; no change was applied without one.

**Rules.** R-LOOK-01 to R-LOOK-13, R-LOOK-16 to R-LOOK-18, R-GFX-40, R-TRL-35.

**Chapters.** [11 Colour and look](../docs/11-colour-and-look.md). Playbook: [colour-grading](../playbooks/colour-grading.md).

**Failure modes.** A match-to-reference LUT applied without a look at it. Skin pushed to a number while the picture looks worse. One grade across the whole episode where cameras differ. Grain added to the interview. A "warmer host message" applied to the guest by mistake. Colour returns too early after the low point.

### Stage 9. Assemble and render

**Purpose.** Build the picture and the mix from the plans, one layer at a time, then render.

**Who.** Editor of record; the orchestrator runs scripts and records builds.

**Inputs.** All plans, `colour-notes.md`, a passing G2, an approved G3.

**Steps.**
1. Light first. Before G3, build and review each pass on proxies at 960 x 540 or lower.
2. Work in the insider's pass order, each pass its own sitting (R-ROL-03, R-TRL-67, R-SND-24): dialogue foundation, music (listen with the dialogue muted, R-SND-23), sound design, B-roll (watch with the sound off to judge pace, R-CUT-30), text, then the platform versions (stage 14). See section 9 for how this meets the planning order.
3. Re-run `coverage.py check` and `validate.py` after each pass; a stale plan stops the render.
4. Write the **render ticket**: build name, scope, resolution, frame rate, expected length (the cut plan's end), audio spec (48 kHz stereo), the licence audit result, and the one-line reason for anything unusual. The director approves it: **G3**.
5. Heavy render at the sequence frame rate with no scaling or rate conversion (R-ING-01). Export to `out/<build>/`. Craft defaults: Rec.709 SDR, 48 kHz stereo, true-peak limiter ceiling about -1 dBTP (R-SND-39, tier C).
6. Record the build in the ledger: build name, input hashes (the `based_on` stamps), tool versions.

**Outputs.** `out/<build>/trailer.mp4` and a render log.

**Gate.** **G3** before step 5.

**Exit checks.** Length equals the cut plan's end within one frame; frame rate equals the brief; first frame is the guest; the file plays end to end.

**Rules.** R-ROL-03, R-TRL-67, R-SND-23, R-SND-24, R-CUT-30, R-ING-01, R-DEL-01.

**Chapters.** [05](../docs/05-cold-open-trailer.md), [15 Export and delivery](../docs/15-export-delivery.md), [17 Tool recipes](../docs/17-tool-recipes.md).

**Failure modes.** A heavy render started "to see" before G3. A render from stale plans. Music, text and B-roll fixed in one pass so no pass is judged on its own. A scaled render. A new build name never recorded, so nobody knows which file was reviewed.

### Stage 10. Machine QA

**Purpose.** Measure what can be measured, in seconds, and put the numbers in one report.

**Who.** qa-gate.

**Inputs.** The render, all plans.

**Steps.** Run these. All are scripts; the agent reads their output, not the video.

```
python3 qa/doac_qa.py out/<build>/trailer.mp4 --mode current --out work/doac_qa.json
python3 qa/check_design.py overlays.json --strict --out work/check_design.json
python3 qa/coverage.py check <project> --strict --out work/coverage.json
python3 process/cutstats.py <project> --json work/cutstats.json
python3 process/validate.py <project>
python3 tools/measure.py work out/<build>/trailer.mp4
python3 tools/overlays_to_captions.py overlays.json -o captions.json     # one pixel box per caption overlay
python3 tools/caption_clear.py out/<build>/trailer.mp4 captions.json --every 5
```

Notes on each.
- `doac_qa.py --mode current` hard checks: picture length 95 to 140 s; median shot 0.8 to 1.4 s; shots per 10 s 5.5 to 9.5; black end of 1.4 s or more; integrated loudness -19.5 to -13 LUFS; true peak -0.5 dBTP or lower (the script prints ffmpeg's dBFS label and records `peak_kind`, "true peak" or "sample peak"; re-measure the delivered file if it says sample peak, see [peak, true peak and sample peak](../docs/00-start-here.md#peak-true-peak-and-sample-peak)); first frame not black. These are alarm bands around eight openings, not targets ([targets, measured ranges and QA fail bands](../docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands)). Soft checks (warn): last 30 s slower than the rest; frame rate 24, 25 or 30; audio in the first 0.5 s; boom at or above -20 dBFS; boom decays below -40 dBFS within 4 s; a near-silent beat before the end (any 0.25 s window below -40 dBFS; the script tests neither the length nor the place, see [near silence, defined once](../docs/00-start-here.md#near-silence-defined-once)). The loudness check reads the trailer picture only (-15.1 to -16.0 LUFS on the four 2025-26 openings in the calibration file), not the 150 s opening files behind R-SND-37. Use `--mode legacy` only for a 2022 look (length 55 to 62 s, median 0.9 to 2.0 s); a 2024-look trailer (about 90 s, one measured clip) runs in `current` mode and fails only the length check, which is expected ([the three looks](../docs/01-format-overview.md#the-three-looks)). For a one-camera edit whose angle changes are crops, add `--thr 0.06`; at the default 0.30 the detector sees almost none of those cuts (for a multi-camera cut keep 0.30). What to change when a check fails, by stage: [when a QA check fails](../docs/16-qa-checklist.md#when-a-qa-check-fails).
- A FAIL is a prompt to look, not a verdict. Known false alarms: a news-style opening runs about 2.6 shots per 10 s (raw detector; about 5.4 corrected, R-CUT-35) and fails the pace check; a trailer with no boom (Pearlman; Zelenskyy fades to silence) warns on the boom check; the quiet Tomlinson opening (-24.9 LUFS on the trailer window) fails the loudness check; raw detectors under-count dissolves and flashes; cropdetect on dark sets gives false letterbox widths (R-QA-20, tier A).
- `tools/measure.py` writes 3 x 3 contact sheets and loudness; `caption_clear.py` needs OpenCV and checks no caption box meets a detected face (Haar misses turned faces, so eyeball the flagged and unflagged shots).
- The audio checks read levels; they do not hear the mix.

The qa-gate writes `qa-report.json` ([schema](schemas/qa-report.json), [example](examples/qa-report.json)): the `machine` block copied from the script outputs, the ten items of the manual checklist printed by `doac_qa.py` as `manual` rows with status `pending`, and one finding per failed or warned check, with severity, rule, tier and method.

**Outputs.** `qa-report.json` (machine part), `work/*.json`.

**Gate.** None.

**Exit checks.** Every hard check passes, or has a finding with a one-line reason (R-QA-02); every WARN has a finding or a note.

**Rules.** R-QA-01, R-QA-02, R-QA-20, R-TRL-01, R-TRL-05, R-TRL-39, R-TRL-40, R-TRL-53, R-TRL-54, R-CUT-01, R-SND-37, R-SND-38, R-CAP-07, R-CAP-08.

**Chapters.** [16 QA checklist](../docs/16-qa-checklist.md). Playbook: [qa-and-review](../playbooks/qa-and-review.md).

**Failure modes.** Treating a hard FAIL as a ship decision or a PASS as a taste approval. Running the script on the trailer plus the host message (it measures the trailer window only). Wrong mode. Reading levels as hearing.

### Stage 11. Review passes

**Purpose.** Two readers who did not make the cut look at it fresh, and a person listens.

**Who.** Two independent-reviewer instances (A and B) and a human listener (the director or the editor of record). The evidence-auditor checks the findings.

**Inputs.** The render (or its contact sheets and frames), the plans, the rule ledger. Reviewers do **not** read the authors' `why` lines or each other's notes until their own findings are filed.

**Steps.**
1. **Reviewer A, the watch pass.** Work from contact sheets and sampled frames, sound off (R-CUT-30). Check: the guest in frame 1 (R-TRL-05); hook words on screen from the first second (R-TRL-09); the ident at the right time (R-TRL-17, R-TRL-18, R-TRL-24); B-roll that pictures a spoken word (R-BRL-01); nothing over the face (R-CAP-08); stacks removed on the cut (R-CAP-38); the low point colour-coded and a lift after it (R-TRL-35); host reactions in the window (R-CUT-11); the end (R-TRL-52 to R-TRL-54).
2. **Reviewer B, the read pass.** Work from the transcript and the plans, against the ten manual-checklist items and the story plan: one moment of value with an item withheld (R-TRL-26, R-TRL-28); two or more unpaid promises, the last the biggest (R-TRL-48 to R-TRL-50, R-TRL-58); no line changes meaning and every splice is covered (R-TRL-62, R-TRL-63); the Jenny test still passes on the cut; respect for the guest and audience (R-QA-10, R-QA-11); the packaging promise is paid (R-STO-21).
3. **Human listen.** One sitting with headphones and one on a laptop speaker, because many viewers listen on a run or at the gym (R-SND-25). Tick the audio items: music entry, near silence before the hit, boom on the black, dialogue always on top (R-TRL-39, R-TRL-53, R-SND-07). Record `method: listened` and the person's name. No agent can fill these.
4. Each reviewer files findings in the `qa-report.json` finding format (the claim block of section 7, plus severity and time): id, severity, claim, rule, tier, basis, method (`measured`, `frames`, `listened`, `read`), time, owner. A finding without a time or a method is not accepted.
5. The evidence-auditor checks that every finding cites an existing rule, states the right tier, and does not present an outside rebuild as DOAC fact. A tier C finding is at most a NOTE or MINOR unless the director opted in.
6. The qa-gate merges both reviewers' findings (dedupe, never edit their wording) into `qa-report.json`.

**Outputs.** Findings in `qa-report.json`; the listen notes.

**Gate.** None.

**Exit checks.** Two reviews filed by different instances; the listen pass signed by a person; no finding is "taste" without a reason (R-QA-02).

**Rules.** R-QA-01, R-QA-02, R-QA-10, R-QA-11, R-CUT-30, R-SND-25, the checklist items in [16](../docs/16-qa-checklist.md).

**Chapters.** [16](../docs/16-qa-checklist.md).

**Failure modes.** Reviewers share context and agree by anchoring. A reviewer reads the author's justification first and finds it persuasive. A reviewer reports "the audio is fine". Findings sit at the wrong severity so a meaning change is a MINOR.

### Stage 12. Fix loop

**Purpose.** Close findings in a bounded number of rounds, with one writer per file and a re-check each time.

**Who.** The writer of each artifact fixes it; the qa-gate re-runs the checks.

**Severity.**

| severity | meaning | example | closes by |
|---|---|---|---|
| BLOCKER | a hard check fails with no reason, a meaning change, an unlicensed asset, a text-over-face, anything in the never-do list | a splice flips a "no" | fix; cannot be waived by an agent |
| MAJOR | a tier A or B rule on story, cut, sound or look is missed with no reason | no near silence before the hit | fix or a written waiver by the director |
| MINOR | polish; a tier B or C deviation | a stack 3 frames late | fix or leave with a note |
| NOTE | observation | a nicer reaction frame exists | no action needed |

**Steps.**
1. The qa-gate sorts findings by severity and owner and sends each owner its list. A reviewer never edits an artifact.
2. Round budget: three rounds (craft default). Each round is a fix, a re-stamp (`coverage.py stamp`), the affected scripts, and a re-render of only the changed passes inside the approved render ticket (R-ROL-05, R-QA-16: time-box every decision). A changed scope (different resolution, length more than about 10 percent) needs a new G3.
3. A finding that re-opens twice stops the loop: the orchestrator asks the director (section 5, item 12).
4. Re-run stage 10, then a short second look at only the touched shots by reviewer A or B (the same instance is allowed here; the independence matters for the first pass).
5. A finding the director waives is recorded in `waivers` with the reason and the director's name.
6. If the director is unhappy, keep working; never release a trailer you are not happy with (R-QA-04). If a good idea cannot be finished properly in time it stays out (R-QA-03).
7. The orchestrator asks for **G4** when no BLOCKER or MAJOR is open, the verdict is `go` or `conditional`, and the completeness-auditor passed.

**Outputs.** Updated plans and render; `qa-report.json` with all findings `fixed`, `waived` or `wontfix` and a verdict.

**Gate.** **G4.**

**Exit checks.** `process/validate.py <project>` passes; the last machine run is on the build being approved; no open BLOCKER or MAJOR.

**Rules.** R-QA-01 to R-QA-05, R-QA-09, R-QA-16, R-ROL-05, R-TRL-63.

**Chapters.** [16](../docs/16-qa-checklist.md), [02](../docs/02-roles-workflow.md).

**Failure modes.** Fixing a finding in a file the fixer does not own. A fix on a stale plan. Waivers by habit. A fourth round because nobody asked. A render of the approved build that is not the build the reviewers saw.

### Stage 13. Packaging

**Purpose.** Write the release package so the title, the thumbnail and the trailer are one promise.

**Who.** packaging-strategist. It can start right after G1 and run in parallel with stages 4 to 12 (R-ROL-04: in the ideal flow the thumbnails arrive about a week ahead and go into testing).

**Inputs.** `story-plan.json` (title angle, thumbnail line), `brief.json`, `research.md`.

**Steps.**
1. **Thumbnail**, 1280 x 720, black or near-black ground (R-PKG-02), two faces with the guest on the left mid-speech (R-PKG-03, R-PKG-04), the claim in white heavy neo-grotesque in 2 to 4 lines (R-PKG-06), exactly one emphasis device, a red box on one word or line (R-PKG-07). Its words are its own hook, never the title's words and never the trailer's first line (R-PKG-09, tier A). The logo corner carries your own brand mark, never DOAC's (see the brand caveat).
2. **Title** in the pattern "Name: claim! claim!" in Title Case, 69 to 99 characters measured (86 to 98 in the 2025-26 look), claims phrased as direct address or admission (R-PKG-11, R-PKG-12); a role descriptor only for a guest unknown to a mass audience (R-PKG-13).
3. **Description** in the eight-part order, 2,441 to 3,532 characters in the sampled episodes (R-PKG-18, R-PKG-19); the chapter list identical to the `chapters` field (R-PKG-25).
4. **Chapters**: "Intro" at 0:00, ending after the trailer, black and host pre-roll (R-PKG-22); finer chapters in current episodes (R-PKG-23); titles written as packaging (R-PKG-24); the host-question cut is the stamp (R-EPI-05).
5. **Tags**: the default six-tag set (R-PKG-21). **Release**: Monday or Thursday about 08:00 UK (R-PKG-28, R-FMT-04).
6. **Tests**: one variable at a time, with the rest held constant (R-PKG-14, R-QA-07); weight packaging at roughly twice the trailer (R-PKG-16, tier B); check topic demand with search data before locking the angle (R-PKG-17).
7. Check the promise: the hook or a later beat of the trailer pays what the title and thumbnail promise (R-STO-21, R-TRL-68).

**Outputs.** `packaging.md` and the thumbnail files in `variants/` or a `packaging/` folder.

**Gate.** Covered by G5.

**Exit checks.** Every `packaging:*` coverage row is decided; character counts are in the file; the thumbnail text differs from the title text and from the trailer's first line.

**Rules.** R-PKG-01 to R-PKG-28, R-STO-21, R-TRL-68, R-QA-07, R-FMT-04.

**Chapters.** [14 Thumbnails, titles and packaging](../docs/14-thumbnails-titles-packaging.md). Playbook: [thumbnails](../playbooks/thumbnails.md).

**Failure modes.** The thumbnail repeats the title. A click-bait claim the episode does not pay. Chapter stamps that do not match the final cut. A logo that is DOAC's. Reach read from view counts captured at different ages (R-PKG-29).

### Stage 14. Variants

**Purpose.** Make the other products from the same story: the 9:16 trailer, a short, a clip, a carousel. They are different products with different grammars (R-CLP-01).

**Who.** shorts-adapter (vertical trailer, short, clip), carousel-designer (carousel).

**Inputs.** The locked trailer or the episode body, `words.json`, `story-plan.json`, `registry.pinned.json`.

**Steps.**
1. **9:16 trailer** (the "ratios" pass; tier C, no DOAC value exists; R-DEL-08). Reframe as a full-height 9:16 window that follows the face, eyes about 28 percent from the top on mediums (R-CLP-17, tier B for the reframe). Re-run `check_design.py` with `format: 9:16`; captions move with the window; the face-clearance check still applies. Needs the coverage row `variant:vertical-9x16` opted in.
2. **Short.** For "three shorts from one long episode" follow the method in [shorts-9x16](../playbooks/shorts-9x16.md) ("Three shorts from a long episode"): choose, count, length, hook, window, captions and ending, each labelled measured or craft default. Pick one system and never blend: System 1 starts mid-claim with the claim on screen as a title box, cuts fast (29.3 cuts per minute measured, a lower bound, mean 2.0 s, longest 5.7 s), and ends on the host's unanswered question over the guest listening, then a "Watch Now" overlay (R-CLP-12, R-CLP-13, R-CLP-16); System 2 is a single speaker, three shots and a persistent bug (R-CLP-18). 9:16, 24 or 30 fps, its own end treatment (R-DEL-07). Caption colour codes the speaker: guest white, host amber (R-CLP-14).
3. **Clip** (the Clips-channel product): one topic of 4:07 to 5:20 from the body of the episode, no cold-open trailer, no bumper (R-CLP-02); open on the host's question (R-CLP-03); no graphics inside the clip (R-CLP-04); about 3 cuts per minute (R-CLP-05); a hard cut to a 9.5 s end card (R-CLP-07); raw interview audio with no bed, a speech-only master of -17 to -19 LUFS, and an end card 4 to 5 dB louder (R-SND-41, R-CLP-09).
4. **Carousel.** A static carousel from the story plan. There is no DOAC measurement for it (R-DEL-08, tier C): it is a craft default and needs the director's opt-in (`variant:carousel`). One idea per slide, the guest's real photos, the same palette mode, open-licence fonts, a final slide that sends people to the full episode.
5. Each variant carries its own mini plan in `variants/` ([schema](schemas/variants.json), [example](examples/variants.json)) and its own checks; `python3 process/validate.py <project>` validates every `variants/short-*.json`, `clip-*.json`, `carousel-*.json` and `vertical-trailer.json` and checks that the word ids they name exist in `words.json`. The shipped content checks are `check_design.py` for any overlays and `doac_qa.py` only for a trailer-shaped file. A carousel is built from the four `carousel-*` components ([carousels](../playbooks/carousels.md); worked example in [examples/carousel-quote-to-6/](examples/carousel-quote-to-6/overlays.json)).

**Outputs.** `variants/short-*.json`, `variants/clip-*.json`, `variants/carousel-*.json` (and `variants/vertical-trailer.json`), valid against [schemas/variants.json](schemas/variants.json), and the rendered files after a G3 for each.

**Gate.** Covered by G5.

**Exit checks.** Every `variant:*` row is decided; each variant states its system and tier; no variant mixes two short systems.

**Rules.** R-CLP-01 to R-CLP-20, R-DEL-07, R-DEL-08, R-SND-41.

**Chapters.** [13 Clips and shorts](../docs/13-clips-and-shorts.md). Playbooks: [shorts-9x16](../playbooks/shorts-9x16.md), [trailer-9x16](../playbooks/trailer-9x16.md), [clips-16x9](../playbooks/clips-16x9.md), [carousels](../playbooks/carousels.md).

**Failure modes.** A short that blends the two systems. A clip with graphics in it. A 9:16 crop that puts the face under the caption. A carousel presented as DOAC practice. Fonts that are not open licence.

### Stage 15. Export, delivery, archive, lessons learned

**Purpose.** Ship the package, freeze the project, and learn.

**Who.** Editor of record exports; the orchestrator runs the checks and writes the lessons; the leak-and-licence-auditor and the completeness-auditor audit before G5.

**Inputs.** The approved build, `packaging.md`, the variants.

**Steps.**
1. Deliver the episode as one 16:9 file with the end card baked in (R-DEL-01); the trailer is its own file. Master near -15 LUFS for a trailer opening, LRA 4 to 8, true peak at or below -0.5 dBTP measured, craft ceiling -1 dBTP (R-SND-37 to R-SND-39). 48 kHz stereo; Rec.709 SDR unless you know otherwise (tier C). Do not upload a subtitle file; burn captions into trailers and shorts only (R-DEL-04, R-EPI-10).
2. Upload to a private link first and check whether monetisation is flagged; asterisk swear words in captions (R-DEL-06, R-QA-19, R-CAP-41).
3. Publish dubbed audio tracks if they exist and add the on-screen notice (R-DEL-03).
4. Ship the release package together: thumbnail, title, description with chapters, tags, end screen, on a Monday or Thursday about 08:00 UK (R-DEL-05, R-PKG-28).
5. The leak-and-licence-auditor checks the deliverables: no private path, name or key in the file names, the description or the file metadata; no DOAC logo or screenshot; every music, footage, photo and font licence is logged; AI footage is disclosed where the brief says so. The completeness-auditor checks every gate is signed and every artifact present.
6. **G5.** The director signs delivery.
7. Do not show the trailer to the guest before release (R-ROL-08, R-QA-22).
8. Archive: freeze the project folder with a hash manifest (`sha256` of every artifact and every deliverable), keep the lossless timeline and graphics project files, mark `sources/` read-only. Nothing is deleted without the director's yes.
9. After release, read the retention curve first and comments second, on every platform the next day (R-QA-08, R-FMT-08); change what repeats. Write `lessons.md`: what failed (with the stage and the finding id), what the evidence tier of the rule that failed was, and a proposal for a ledger change. Proposals go to the playbook's maintainers as issues. A run never edits `reference/rules.json`, and one trailer is one data point, not a new tier A rule. Each trailer is 1 percent better than the last (R-QA-05).

**Outputs.** Delivered files, `archive/` with the manifest, `lessons.md`, final ledger entries.

**Gate.** **G5.**

**Exit checks.** The manifest verifies; every gate is `approved`; the ledger has no open line.

**Rules.** R-DEL-01 to R-DEL-08, R-SND-37 to R-SND-39, R-PKG-28, R-QA-05, R-QA-08, R-QA-19, R-QA-22, R-ROL-08.

**Chapters.** [15 Export and delivery](../docs/15-export-delivery.md), [17](../docs/17-tool-recipes.md). Playbook: [export-and-delivery](../playbooks/export-and-delivery.md).

**Failure modes.** A private path in the file metadata. A scaled export. A subtitle file uploaded. A release before the private-link check. Lessons that quietly turn one result into a rule.

## 9. Planning order and build order

The brief lists the planning stages as B-roll (5), captions and graphics (6), sound (7), colour (8). The insider's build order is different: dialogue foundation, music, sound design, B-roll, text, ratios (R-ROL-03, R-TRL-67, R-SND-24; tier B). Both are right, for different jobs.

- **Planning** (stages 5 to 8) is paperwork on top of a locked dialogue. The order there is by dependency: the B-roll plan feeds the overlay plan (a graphic sits on a B-roll shot), and all of them feed the coverage table.
- **Building and reviewing** (stage 9 onward) follows the insider's pass order, one layer per sitting, so that each layer is judged on its own: music with the dialogue muted, picture with the sound off.
- If a plan is changed during the build, re-stamp and re-check before the next pass.

## 10. Parallelism

| can run in parallel | cannot |
|---|---|
| Stage 1: transcript, proxies, research normalising | Stage 2 before the transcript exists |
| Stage 2: the director's reading with the agent's harvest; harvest by section (one merge) | Stage 3 before the director has chosen a hook |
| Stages 5, 6 (drafting), 7 and 8 after the dialogue lock: each reads the cut plan and writes only its own file | Any of 5 to 8 before the dialogue lock (R-ROL-03: dialogue first) |
| Stage 13 from G1 onward, and clips or shorts from the episode body | Stage 6's final `overlays.json` before the B-roll plan is final (it carries the B-roll plan's hash) |
| Reviewer A and reviewer B in stage 11 | Reviewer A and B sharing notes before both file |
| The three auditors, each on its own scope | G3 before G2; any heavy render before G3 |
| Light previews of different passes | Two writers on one artifact, ever |
| Stage 14 clips and carousel any time after G1 | The 9:16 trailer before the picture lock |

Fan-out limits (craft default): at most four agents at once, because each returns a report the orchestrator must read, and the director's attention is the real constraint. Give every parallel agent a disjoint output file.

## 11. The run ledger

`RUN-LEDGER.md` is an append-only table. One line per agent run and one per human decision. The orchestrator writes it, from each agent's `RESULT` and `TIER` lines.

Columns: time, stage, agent, task, artifact in, artifact out, tiers of the claims relied on, result. An example is in [examples/RUN-LEDGER.md](examples/RUN-LEDGER.md).

Practice.
- Write the line when the run ends, not later; the ledger is how a new session resumes.
- Record the director's decisions at the gates with the date and the exact answer ("approved", or the change requested).
- Record the build name and the hashes (`based_on`) of each render.
- When an agent returns `OPEN` questions, write them in the ledger until answered.
- Never rewrite a line. A correction is a new line that cites the old one.
- The ledger holds no secrets, no personal data and no private paths.

## 12. Token-saving: scripts for bulk, agents for judgement

| job | do it with | why |
|---|---|---|
| transcript normalising, word ids | `tools/transcript_tools.py`, `process/words_convert.py` | deterministic |
| ranking candidate windows | `tools/harvest_quotes.py` | finds lines to read; does not choose |
| cut-list maths: pace, mix, host timing, onset alignment | `process/cutstats.py` | arithmetic, not reading |
| schema and cross-file checks | `process/validate.py` | exact |
| overlays against components, era rules, face clearance | `qa/check_design.py` | exact |
| coverage of components, shots and rows | `qa/coverage.py` | exact; the table is a file, not a conversation |
| loudness, true peak, black, shot detection | `qa/doac_qa.py`, `tools/measure.py` | measured |
| caption-to-face overlap in a render | `tools/caption_clear.py` | measured |
| rule lookup, id validity | `reference/rules.json`, `qa/check_repo.py` | never from memory |
| the hook, the value line, the withheld item, the story shape | agent proposes, **director chooses** | judgement and taste (R-STO-02) |
| the review of a cut against rules | independent reviewer | judgement, fresh eyes |
| the Jenny test, meaning risks | story-editor, reviewer | judgement |

Practices.
- **Read less, grep more.** An agent given a 2-hour transcript reads it in chunks and keeps a short candidate list, not a summary of everything.
- **Hand over files, not paragraphs.** A brief to an agent names the files to read and the one file to write.
- **Scripts first.** If an agent finds itself counting, summing, converting or diffing, stop and write or run a script.
- **Cache by hash.** The `based_on` stamps mean a plan whose upstream files have not changed does not need re-reading or re-checking.
- **Short reports.** A report is the block in section 7. Long prose goes in the artifact, not the chat.
- **Right-size the model.** Mechanical roles (transcript-analyst, qa-gate, completeness-auditor, leak-and-licence-auditor) can run on a smaller model; story-editor, cut-planner and the reviewers should not. Every agent file says `model: inherit`; the director can override per run.

## 13. Commands in one place

```
python3 process/validate.py                       # shipped examples and the validator's own mutation tests
python3 process/validate.py <project>             # a real project: missing artefacts are SKIPPED, invalid ones fail
python3 process/validate.py <project> --require-all   # every artefact must exist (before G5, or in CI)
python3 qa/coverage.py init <project> [--skeleton]
python3 qa/coverage.py stamp <project>
python3 qa/coverage.py check <project> [--strict] [--no-write] [--out summary.json]
python3 qa/check_design.py <project>/overlays.json [--strict]
python3 process/cutstats.py <project> [--json out.json]
python3 qa/doac_qa.py <trailer.mp4> --mode current [--thr 0.06] --out report.json
python3 qa/check_repo.py                          # front matter, links, unknown rule ids; also rewrites components/registry.json
python3 tools/build_rule_index.py                 # regenerate reference/RULE-INDEX.md
python3 tools/build_registry.py                   # regenerate components/registry.json
```

Order inside a project: `stamp` after a plan is final, `init` when the cut plan changes, `check` before G2 and again before G3. `init` pins the registry, so a component library that grows later does not move the goalposts; re-pin deliberately by deleting `registry.pinned.json` and re-running `init`, and say so in the ledger.

## 14. Brand and licence caveats

- DOAC's name, logo, bumper and thumbnail logo are its trademarks and not yours. The playbook documents the format in its own words; the components render the style, not the brand. Put your own mark where the logo corner goes. Write "DOAC-style" only in private working files, not on a deliverable.
- Do not reproduce DOAC frames. Cite as "Reference frame: <source id> at <time>".
- Music, footage, photos and archive all need a logged licence before G3. Say "a licensed music library" in plans; do not name a paid service in a public file.
- Quote at most one short line (under 15 words) per source in any public text.
- Fonts are the open-licence set in `design/tokens.json`. No font file is shipped in the repository.
- This is an unofficial, independent study. Nothing here is endorsed by, or describes the internal process of, the show.

<!-- nav:start -->
## Navigation: every hub, playbook, skill and agent

Hubs: [Root README](../README.md) | [Start here (docs/00)](../docs/00-start-here.md) | [Skills index](../skills/README.md) | [Playbooks index](../playbooks/README.md) | [Agents index](../agents/README.md)

Playbooks (19): [broll-and-archive](../playbooks/broll-and-archive.md), [captions-and-typography](../playbooks/captions-and-typography.md), [carousels](../playbooks/carousels.md), [clips-16x9](../playbooks/clips-16x9.md), [colour-grading](../playbooks/colour-grading.md), [editing-process](../playbooks/editing-process.md), [episode-16x9](../playbooks/episode-16x9.md), [export-and-delivery](../playbooks/export-and-delivery.md), [graphics-and-components](../playbooks/graphics-and-components.md), [production-process](../playbooks/production-process.md), [qa-and-review](../playbooks/qa-and-review.md), [recipes](../playbooks/recipes.md), [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), [shorts-9x16](../playbooks/shorts-9x16.md), [sound-design-and-style](../playbooks/sound-design-and-style.md), [thumbnails](../playbooks/thumbnails.md), [trailer-16x9](../playbooks/trailer-16x9.md), [trailer-9x16](../playbooks/trailer-9x16.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md)

Skills (17): [doac-broll-archive](../skills/doac-broll-archive/SKILL.md), [doac-captions-typography](../skills/doac-captions-typography/SKILL.md), [doac-carousels](../skills/doac-carousels/SKILL.md), [doac-clips-16x9](../skills/doac-clips-16x9/SKILL.md), [doac-colour-look](../skills/doac-colour-look/SKILL.md), [doac-cutting-and-zooms](../skills/doac-cutting-and-zooms/SKILL.md), [doac-episode-body](../skills/doac-episode-body/SKILL.md), [doac-export-delivery](../skills/doac-export-delivery/SKILL.md), [doac-graphics-components](../skills/doac-graphics-components/SKILL.md), [doac-ingest-and-prep](../skills/doac-ingest-and-prep/SKILL.md), [doac-orchestrator](../skills/doac-orchestrator/SKILL.md), [doac-packaging](../skills/doac-packaging/SKILL.md), [doac-qa](../skills/doac-qa/SKILL.md), [doac-shorts-9x16](../skills/doac-shorts-9x16/SKILL.md), [doac-sound-design](../skills/doac-sound-design/SKILL.md), [doac-story-harvest](../skills/doac-story-harvest/SKILL.md), [doac-trailer-16x9](../skills/doac-trailer-16x9/SKILL.md)

Agents (17): [broll-researcher](../agents/broll-researcher.md), [caption-designer](../agents/caption-designer.md), [carousel-designer](../agents/carousel-designer.md), [colour-advisor](../agents/colour-advisor.md), [completeness-auditor](../agents/completeness-auditor.md), [cut-planner](../agents/cut-planner.md), [evidence-auditor](../agents/evidence-auditor.md), [graphics-designer](../agents/graphics-designer.md), [independent-reviewer](../agents/independent-reviewer.md), [leak-and-licence-auditor](../agents/leak-and-licence-auditor.md), [orchestrator](../agents/orchestrator.md), [packaging-strategist](../agents/packaging-strategist.md), [qa-gate](../agents/qa-gate.md), [shorts-adapter](../agents/shorts-adapter.md), [sound-designer](../agents/sound-designer.md), [story-editor](../agents/story-editor.md), [transcript-analyst](../agents/transcript-analyst.md)

Also: [examples](../examples/README.md), [research](../research/README.md), [fonts](../fonts/README.md), [design system](../design/DESIGN.md), [example coverage table](examples/COVERAGE.md), [components](../components/registry.json), [QA scripts](../qa/doac_qa.py), [tools](../tools/measure.py)
<!-- nav:end -->
