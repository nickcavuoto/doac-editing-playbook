---
title: Agents for the DOAC-style process
summary: Seventeen Claude Code subagent definitions, one per role in the agentic process, with how to install them, how the orchestrator dispatches them and an example prompt.
status: draft for review; unofficial independent study; a craft default, not a DOAC tool
evidence tier mix: "C (craft default): the roles are our split of the work; the rule ids each agent obeys keep their own tiers (A, B, C) as in the ledger"
---

# Agents for the DOAC-style process

Each file in this folder is a subagent definition in Claude Code format: front matter with `name`, `description`, `tools` and `model: inherit`, then a prompt. Together they run the process in [../process/AGENTIC-PROCESS.md](../process/AGENTIC-PROCESS.md). A human director owns the story and signs every gate; the agents propose, plan, check and report.

| agent | stage | does |
|---|---|---|
| [orchestrator](orchestrator.md) | all | main-thread dispatcher, ledger-keeper, gate-keeper |
| [transcript-analyst](transcript-analyst.md) | 1 | word-level `words.json`, research sheet, ingest log |
| [story-editor](story-editor.md) | 2, 3 | three hook candidates, value and withheld item, low point, loops; writes the story plan from the director's choices |
| [cut-planner](cut-planner.md) | 4, 12 | dialogue foundation, `cut-plan.json` |
| [broll-researcher](broll-researcher.md) | 5 | `broll-plan.json`, every shot tied to a word |
| [caption-designer](caption-designer.md) | 6 | captions and `overlays.json` |
| [graphics-designer](graphics-designer.md) | 6 | graphics requests for the overlay file |
| [sound-designer](sound-designer.md) | 7 | `sound-plan.json` (cannot hear) |
| [colour-advisor](colour-advisor.md) | 8 | before and after stills; never grades |
| [qa-gate](qa-gate.md) | 10, 12 | machine QA and `qa-report.json` |
| [independent-reviewer](independent-reviewer.md) | 11 | fresh-eyes watch pass and read pass |
| [packaging-strategist](packaging-strategist.md) | 13 | thumbnail brief, title, description, chapters |
| [shorts-adapter](shorts-adapter.md) | 14 | 9:16 trailer, short, clip |
| [carousel-designer](carousel-designer.md) | 14 | static carousel (tier C) |
| [evidence-auditor](evidence-auditor.md) | 3, 6, 11 (G1, before G3, G4) | checks rule ids, tiers, basis labels |
| [completeness-auditor](completeness-auditor.md) | before G2, G4, G5 | checks nothing is missing |
| [leak-and-licence-auditor](leak-and-licence-auditor.md) | before G3, G5 | licences, privacy, brand |

## Install

Claude Code reads user-level agents from `$HOME/.claude/agents` and project-level agents from `.claude/agents` in a project. Install the definitions (not this README) into whichever you use. First look at what is already there, so that no existing agent with the same name is overwritten.

```bash
mkdir -p "$HOME/.claude/agents"
ls "$HOME/.claude/agents"
for f in agents/*.md; do
  [ "$(basename "$f")" = "README.md" ] && continue
  cp -n "$f" "$HOME/.claude/agents/"
done
```

`cp -n` does not overwrite. If a file already exists, compare it before replacing it. Restart Claude Code, or open the `/agents` view, and check that all seventeen names are listed.

The agents refer to paths such as `process/`, `qa/`, `tools/` and `reference/`. Start the session from the root of this repository, or set `export DOAC_PLAYBOOK=/path/to/this/repository` and have the agents call scripts as `python3 "$DOAC_PLAYBOOK/qa/coverage.py" ...` (the same variable the skills use, see [`../skills/README.md`](../skills/README.md)). Keep each production in its own project folder next to or inside the repository, not in it. The skills are installed separately: `cp -R skills/doac-* "$HOME/.claude/skills/"` (never copy `skills/README.md` or this file as a skill or agent).

## Run the orchestrator as the main session

A Claude Code subagent cannot start another subagent. So the orchestrator must be the session itself, not a subagent of a session:

```bash
claude --agent orchestrator
```

If your version does not have the `--agent` flag, start Claude Code normally and begin the session with the text of `orchestrator.md` as the instructions (or set it as the default agent in your settings). Check `claude --help` for your version. In older versions the tool the orchestrator uses to start other agents is called Task; in newer ones it is called Agent. The definition lists `Agent`; if your build only knows `Task`, edit the `tools` line of `orchestrator.md`.

## How the orchestrator dispatches

1. It reads the project's `brief.json` and `RUN-LEDGER.md`, runs `python3 process/validate.py <project>` and `python3 qa/coverage.py check <project> --no-write`, and finds the first stage whose outputs are missing or stale.
2. It starts the right agent with a short brief that names the files to read, the single file to write, the rule ids of the stage and the report block. Agents are started by name from the table above.
3. When the agent returns, the orchestrator runs the scripts itself (it does not take the agent's word) and appends a line to the ledger.
4. At every gate (G0 to G5) it stops, gives the director a one-screen summary and waits. It records the director's exact answer.
5. It runs at most four agents at once, each with its own output file. Stages 5 to 8 can run side by side after the dialogue lock; stage 4 cannot overlap them.

A dispatch brief looks like this:

```
Stage 4, dialogue foundation. Agent: cut-planner.
Goal: build cut-plan.json for the chosen hook and story plan.
Read: story-plan.json, words.json, ingest-log.md, brief.json.
Write: cut-plan.json only.
Rules: R-TRL-33, R-CUT-01 to R-CUT-23, R-CUT-28, R-TRL-62, R-TRL-63.
Checks you must run: python3 process/cutstats.py <project>; python3 process/validate.py <project>.
Stop and report if: a splice could change meaning; a host reaction is missing; the first frame is not the guest.
End with the report block.
```

## Example prompt to start a package

```
Start a new package with the orchestrator.
Project folder: projects/example-guest (create it; sources go in projects/example-guest/sources).
Product: trailer. Era: current. 25 fps. Master 3840 x 2160. Restrained palette. 9:16 version: not now.
Guest: a sleep researcher, an expert with a method. Release on a Thursday at 08:00 UK; lock the Tuesday before.
Approver: me. Tier C opt-ins: none. AI footage and AI voice: none.
Run stage 0 with me now (ask what is missing), then stop at G0.
I will read the whole transcript myself at stage 2 and choose the hook myself at stage 3.
```

For later stages, the same session continues: "G0 approved. Go on to stage 1." The orchestrator will not skip a gate on its own.

## House rules for every agent

- Cite a rule id, its tier and its basis for every claim; "no rule" means craft default (tier C).
- Write only your own file; file a finding or an OPEN question otherwise.
- Never approve a gate, auto-grade colour, change what a guest meant, or render heavy before G3.
- You cannot hear. Say what you measured, read or looked at, and nothing more.
- Use scripts for bulk work; spend tokens on judgement.

The full lists are in [../process/AGENTIC-PROCESS.md](../process/AGENTIC-PROCESS.md), sections 5 and 6.

## Changing an agent

Edit the file, keep `model: inherit`, keep the report block, and run `python3 qa/check_repo.py` to catch unknown rule ids and broken links. Do not give an agent more tools than it needs: the reviewers and auditors have no Write tool on purpose.

<!-- nav:start -->
## Navigation: every hub, playbook, skill and agent

Hubs: [Root README](../README.md) | [Start here (docs/00)](../docs/00-start-here.md) | [Skills index](../skills/README.md) | [Playbooks index](../playbooks/README.md) | [Agentic process A to Z](../process/AGENTIC-PROCESS.md)

Playbooks (19): [broll-and-archive](../playbooks/broll-and-archive.md), [captions-and-typography](../playbooks/captions-and-typography.md), [carousels](../playbooks/carousels.md), [clips-16x9](../playbooks/clips-16x9.md), [colour-grading](../playbooks/colour-grading.md), [editing-process](../playbooks/editing-process.md), [episode-16x9](../playbooks/episode-16x9.md), [export-and-delivery](../playbooks/export-and-delivery.md), [graphics-and-components](../playbooks/graphics-and-components.md), [production-process](../playbooks/production-process.md), [qa-and-review](../playbooks/qa-and-review.md), [recipes](../playbooks/recipes.md), [script-and-quote-harvesting](../playbooks/script-and-quote-harvesting.md), [shorts-9x16](../playbooks/shorts-9x16.md), [sound-design-and-style](../playbooks/sound-design-and-style.md), [thumbnails](../playbooks/thumbnails.md), [trailer-16x9](../playbooks/trailer-16x9.md), [trailer-9x16](../playbooks/trailer-9x16.md), [zoom-ins-and-punch-ins](../playbooks/zoom-ins-and-punch-ins.md)

Skills (17): [doac-broll-archive](../skills/doac-broll-archive/SKILL.md), [doac-captions-typography](../skills/doac-captions-typography/SKILL.md), [doac-carousels](../skills/doac-carousels/SKILL.md), [doac-clips-16x9](../skills/doac-clips-16x9/SKILL.md), [doac-colour-look](../skills/doac-colour-look/SKILL.md), [doac-cutting-and-zooms](../skills/doac-cutting-and-zooms/SKILL.md), [doac-episode-body](../skills/doac-episode-body/SKILL.md), [doac-export-delivery](../skills/doac-export-delivery/SKILL.md), [doac-graphics-components](../skills/doac-graphics-components/SKILL.md), [doac-ingest-and-prep](../skills/doac-ingest-and-prep/SKILL.md), [doac-orchestrator](../skills/doac-orchestrator/SKILL.md), [doac-packaging](../skills/doac-packaging/SKILL.md), [doac-qa](../skills/doac-qa/SKILL.md), [doac-shorts-9x16](../skills/doac-shorts-9x16/SKILL.md), [doac-sound-design](../skills/doac-sound-design/SKILL.md), [doac-story-harvest](../skills/doac-story-harvest/SKILL.md), [doac-trailer-16x9](../skills/doac-trailer-16x9/SKILL.md)

Agents (17): [broll-researcher](broll-researcher.md), [caption-designer](caption-designer.md), [carousel-designer](carousel-designer.md), [colour-advisor](colour-advisor.md), [completeness-auditor](completeness-auditor.md), [cut-planner](cut-planner.md), [evidence-auditor](evidence-auditor.md), [graphics-designer](graphics-designer.md), [independent-reviewer](independent-reviewer.md), [leak-and-licence-auditor](leak-and-licence-auditor.md), [orchestrator](orchestrator.md), [packaging-strategist](packaging-strategist.md), [qa-gate](qa-gate.md), [shorts-adapter](shorts-adapter.md), [sound-designer](sound-designer.md), [story-editor](story-editor.md), [transcript-analyst](transcript-analyst.md)

Also: [examples](../examples/README.md), [research](../research/README.md), [fonts](../fonts/README.md), [design system](../design/DESIGN.md), [example coverage table](../process/examples/COVERAGE.md), [components](../components/registry.json), [QA scripts](../qa/doac_qa.py), [tools](../tools/measure.py)
<!-- nav:end -->
