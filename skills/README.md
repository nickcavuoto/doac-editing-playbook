# Skills

Seventeen Claude Code skills that turn the playbook into procedures an agent (or a person) can follow. Each skill is a focused, self-contained `SKILL.md` grounded in the chapters under [`../docs/`](../docs/00-start-here.md) and the rule ledgers in [`../reference/`](../reference/). Each lists inputs, steps, outputs, QA gates, common mistakes and evidence limits, cites rule ids with tiers (A measured on two or more files, B one source, C craft default), and links to its playbook. This is an unofficial independent study of the Diary of a CEO (DOAC) editing style, not endorsed by DOAC.

## Install

Skills are folders. Copy the ones you want into your Claude Code skills folder, which is the `skills` folder inside the `.claude` folder of your home directory. Copy the `doac-*` folders only: this `README.md` is an index, not a skill.

```bash
mkdir -p "$HOME/.claude/skills" "$HOME/.claude/agents"
cp -R skills/doac-* "$HOME/.claude/skills/"
export DOAC_PLAYBOOK=/path/to/this/repository      # put this line in your shell profile
```

Install a single skill by copying only its folder, for example `skills/doac-qa`. For a project-only install, copy into `.claude/skills/` inside that project instead. Start a new session so the skills load. The agent roles are installed separately (copy only the agent files, never `agents/README.md`; the commands are in [`../agents/README.md`](../agents/README.md) and the root [README](../README.md)).

**Where the scripts are.** The skills call scripts and read files by repository-relative paths (`tools/`, `qa/`, `process/`, `components/`, `design/`, `reference/`). After the copy, a path such as `../../process/AGENTIC-PROCESS.md` in a `SKILL.md` points into your Claude Code skills folder (the `skills` folder inside the `.claude` folder of your home directory), not into this repository, and a relative `python3 tools/...` only works from the repository root. Use one of two ways:

1. Start the session from the repository root (`cd /path/to/repo && claude`), so every relative path resolves; or
2. Set `DOAC_PLAYBOOK` to the repository path, as above, and call scripts through it: `python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" my-trailer.mp4 --mode current`. Each skill's tools section shows its commands this way. If a skill cannot read a repository file, it asks you for the repository path rather than guessing.

Project files (`words.json`, `cut-plan.json`, `overlays.json` ...) belong in your production's own folder, not in the repository; pass that folder to the scripts (`python3 "$DOAC_PLAYBOOK/process/validate.py" <project>`).

Each skill's front matter has `name` and `description` (what it does and when to trigger, with trigger phrases); the other fields (`title`, `summary`, `status`, `evidence tier mix`) are for readers; `python3 qa/check_repo.py` only requires that every skill starts with a front-matter block, that its relative links resolve and that its rule ids exist.

To use the agent roles named in the orchestrator, see [`../agents/`](../agents/) and [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md). The agent process needs the orchestrator to run as the main session, because a subagent cannot spawn subagents.

## Index

| skill | what it does | stage | playbook | chapter |
|---|---|---|---|---|
| [doac-orchestrator](doac-orchestrator/SKILL.md) | router: asks only what cannot be inferred, writes the brief, dispatches the other skills and agents, holds gates G0-G5 | 0-15 | [production-process](../playbooks/production-process.md) | [02](../docs/02-roles-workflow.md) |
| [doac-ingest-and-prep](doac-ingest-and-prep/SKILL.md) | frame rate, master size, transcript with word times, coverage map, selects | 1 | [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md) | [03](../docs/03-inputs-and-ingest.md) |
| [doac-story-harvest](doac-story-harvest/SKILL.md) | read the whole transcript, three hooks, value and withheld item, low and lift, final loop, Jenny test, `harvest_quotes.py` | 2-3, G1 | [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md) | [04](../docs/04-pre-edit-story-work.md) |
| [doac-trailer-16x9](doac-trailer-16x9/SKILL.md) | the 99.6-135.4 s cold-open trailer from story sheet to ending | 4-12 | [trailer-16x9](../playbooks/trailer-16x9.md) | [05](../docs/05-cold-open-trailer.md) |
| [doac-cutting-and-zooms](doac-cutting-and-zooms/SKILL.md) | cut grammar, re-angling, reactions, J and L cuts, punch-ins, focus pulls | 4, 12 | [editing-process](../playbooks/editing-process.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md) | [06](../docs/06-cutting-grammar.md) |
| [doac-captions-typography](doac-captions-typography/SKILL.md) | word-stack captions, colour meaning, timing, fonts by class | 6 | [captions-and-typography](../playbooks/captions-and-typography.md), [trailer-16x9](../playbooks/trailer-16x9.md) | [07](../docs/07-captions-typography.md) |
| [doac-graphics-components](doac-graphics-components/SKILL.md) | idents, cards, transitions, letterbox, flashes, rendering from `components/` | 6 | [graphics-and-components](../playbooks/graphics-and-components.md), [trailer-16x9](../playbooks/trailer-16x9.md) | [08](../docs/08-graphics.md) |
| [doac-broll-archive](doac-broll-archive/SKILL.md) | motivated B-roll, source order, stills, stock, AI footage limits | 5 | [broll-and-archive](../playbooks/broll-and-archive.md), [trailer-16x9](../playbooks/trailer-16x9.md) | [09](../docs/09-broll-stills-archive.md) |
| [doac-sound-design](doac-sound-design/SKILL.md) | genre first, near silence, hit, boom, SFX restraint, loudness | 7 | [sound-design-and-style](../playbooks/sound-design-and-style.md) | [10](../docs/10-sound.md) |
| [doac-colour-look](doac-colour-look/SKILL.md) | manual grading discipline, beat colour, report a before and after | 8 | [colour-grading](../playbooks/colour-grading.md) | [11](../docs/11-colour-and-look.md) |
| [doac-episode-body](doac-episode-body/SKILL.md) | opening block, body at about 3.2 cuts per minute, chapters, photo cards, reads, end card | 4-12 | [episode-16x9](../playbooks/episode-16x9.md) | [12](../docs/12-full-episode.md) |
| [doac-clips-16x9](doac-clips-16x9/SKILL.md) | 4:07-5:20 Clips-channel clip | 4-12 | [clips-16x9](../playbooks/clips-16x9.md) | [13](../docs/13-clips-and-shorts.md) |
| [doac-shorts-9x16](doac-shorts-9x16/SKILL.md) | 9:16 short: measured System 1 then labelled adaptation | 14 | [shorts-9x16](../playbooks/shorts-9x16.md), [trailer-9x16](../playbooks/trailer-9x16.md) | [13](../docs/13-clips-and-shorts.md) |
| [doac-carousels](doac-carousels/SKILL.md) | swipe slides, an adaptation (tier C) | 14 | [carousels](../playbooks/carousels.md) | [07](../docs/07-captions-typography.md), [14](../docs/14-thumbnails-titles-packaging.md) |
| [doac-packaging](doac-packaging/SKILL.md) | thumbnail, title, description, chapters, tags, release slot | 13 | [thumbnails](../playbooks/thumbnails.md) | [14](../docs/14-thumbnails-titles-packaging.md) |
| [doac-export-delivery](doac-export-delivery/SKILL.md) | frame rate, size, loudness, private-link check, archive | 15, G5 | [export-and-delivery](../playbooks/export-and-delivery.md), [production-process](../playbooks/production-process.md) | [15](../docs/15-export-delivery.md) |
| [doac-qa](doac-qa/SKILL.md) | `doac_qa.py`, `check_design.py`, `coverage.py`, `measure.py`, review checklists, G4 | 10-12, G4 | [qa-and-review](../playbooks/qa-and-review.md), [production-process](../playbooks/production-process.md) | [16](../docs/16-qa-checklist.md) |

## Which skill for which job

| the request | start with | then |
|---|---|---|
| "Make a trailer for this episode" | doac-orchestrator | ingest-and-prep, story-harvest, trailer-16x9, then the pass skills (sound-design, broll-archive, captions-typography, graphics-components, colour-look), qa, export-delivery |
| "Cut the full episode" | doac-orchestrator | ingest-and-prep, episode-body, cutting-and-zooms, qa, packaging, export-delivery |
| "Pull a clip" | doac-clips-16x9 | qa, export-delivery |
| "Make a vertical short" | doac-shorts-9x16 | captions-typography, qa, export-delivery |
| "Turn it into a carousel" | doac-carousels | packaging (for the cover promise) |
| "Find the hook" or "pick quotes" | doac-story-harvest | (a human chooses) |
| "Package it" (thumbnail, title, description) | doac-packaging | export-delivery |
| "Check it" or "ready to ship?" | doac-qa | fix loop, then export-delivery |
| "Grade it" or "fix the colour" | doac-colour-look (reports a before and after; changes nothing unasked) | |
| "Sound feels flat" | doac-sound-design | qa |
| "Not sure what I need" | doac-orchestrator | |

## Rules every skill shares

- Never mix the 2022 legacy look and the 2025-26 current look (R-FMT-02). With no era stated, use 2025-26.
- Read the whole transcript first; an AI never chooses the hook (R-STO-01, R-STO-02, R-TOOL-04).
- Never change what a guest meant; never shorten a vulnerable moment for pace (R-QA-09, R-QA-10).
- Colour is graded by hand; a proposed change is a reported before and after, never a silent edit.
- Carousels and every unmeasured part of shorts are labelled "Adaptation (craft default), not measured on DOAC" (tier C).
- Use open-licence fonts only (Inter, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue); never ship font files; use a licensed music library and name none.
- Frame rates 24, 25 or 30; a 16:9 master with a 9:16 vertical cut.
- Scripts for bulk work, agents for judgement ([`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md) section 12).
- Agents cannot hear: a person runs the listen pass.

## Tools these skills call

[`../tools/transcript_tools.py`](../tools/transcript_tools.py), [`../tools/harvest_quotes.py`](../tools/harvest_quotes.py), [`../tools/measure.py`](../tools/measure.py), [`../tools/caption_clear.py`](../tools/caption_clear.py); [`../qa/doac_qa.py`](../qa/doac_qa.py), [`../qa/check_design.py`](../qa/check_design.py), [`../qa/coverage.py`](../qa/coverage.py); [`../process/validate.py`](../process/validate.py), [`../process/cutstats.py`](../process/cutstats.py), [`../process/words_convert.py`](../process/words_convert.py); [`../components/`](../components/) with its [registry](../components/registry.json) and `_lib/render.py`.

<!-- nav:start -->
## Navigation: every hub, playbook, skill and agent

Hubs: [Root README](../README.md) | [Start here (docs/00)](../docs/00-start-here.md) | [Playbooks index](../playbooks/README.md) | [Agents index](../agents/README.md) | [Agentic process A to Z](../process/AGENTIC-PROCESS.md)

Playbooks (19): [broll-and-archive](../playbooks/broll-and-archive.md), [captions-and-typography](../playbooks/captions-and-typography.md), [carousels](../playbooks/carousels.md), [clips-16x9](../playbooks/clips-16x9.md), [colour-grading](../playbooks/colour-grading.md), [editing-process](../playbooks/editing-process.md), [episode-16x9](../playbooks/episode-16x9.md), [export-and-delivery](../playbooks/export-and-delivery.md), [graphics-and-components](../playbooks/graphics-and-components.md), [production-process](../playbooks/production-process.md), [qa-and-review](../playbooks/qa-and-review.md), [recipes](../playbooks/recipes.md), [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), [shorts-9x16](../playbooks/shorts-9x16.md), [sound-design-and-style](../playbooks/sound-design-and-style.md), [thumbnails](../playbooks/thumbnails.md), [trailer-16x9](../playbooks/trailer-16x9.md), [trailer-9x16](../playbooks/trailer-9x16.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md)

Skills (17): [doac-broll-archive](doac-broll-archive/SKILL.md), [doac-captions-typography](doac-captions-typography/SKILL.md), [doac-carousels](doac-carousels/SKILL.md), [doac-clips-16x9](doac-clips-16x9/SKILL.md), [doac-colour-look](doac-colour-look/SKILL.md), [doac-cutting-and-zooms](doac-cutting-and-zooms/SKILL.md), [doac-episode-body](doac-episode-body/SKILL.md), [doac-export-delivery](doac-export-delivery/SKILL.md), [doac-graphics-components](doac-graphics-components/SKILL.md), [doac-ingest-and-prep](doac-ingest-and-prep/SKILL.md), [doac-orchestrator](doac-orchestrator/SKILL.md), [doac-packaging](doac-packaging/SKILL.md), [doac-qa](doac-qa/SKILL.md), [doac-shorts-9x16](doac-shorts-9x16/SKILL.md), [doac-sound-design](doac-sound-design/SKILL.md), [doac-story-harvest](doac-story-harvest/SKILL.md), [doac-trailer-16x9](doac-trailer-16x9/SKILL.md)

Agents (17): [broll-researcher](../agents/broll-researcher.md), [caption-designer](../agents/caption-designer.md), [carousel-designer](../agents/carousel-designer.md), [colour-advisor](../agents/colour-advisor.md), [completeness-auditor](../agents/completeness-auditor.md), [cut-planner](../agents/cut-planner.md), [evidence-auditor](../agents/evidence-auditor.md), [graphics-designer](../agents/graphics-designer.md), [independent-reviewer](../agents/independent-reviewer.md), [leak-and-licence-auditor](../agents/leak-and-licence-auditor.md), [orchestrator](../agents/orchestrator.md), [packaging-strategist](../agents/packaging-strategist.md), [qa-gate](../agents/qa-gate.md), [shorts-adapter](../agents/shorts-adapter.md), [sound-designer](../agents/sound-designer.md), [story-editor](../agents/story-editor.md), [transcript-analyst](../agents/transcript-analyst.md)

Also: [examples](../examples/README.md), [research](../research/README.md), [fonts](../fonts/README.md), [design system](../design/DESIGN.md), [example coverage table](../process/examples/COVERAGE.md), [components](../components/registry.json), [QA scripts](../qa/doac_qa.py), [tools](../tools/measure.py)
<!-- nav:end -->
