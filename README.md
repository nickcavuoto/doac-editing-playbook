# The DOAC-Style Editing Playbook

An open, evidence-tiered playbook, component library, QA toolkit and agent kit for cutting video in the style of *The Diary of a CEO* (DOAC): the cold-open trailer, the full-episode body, Clips, vertical Shorts, carousels, thumbnails and packaging, from raw footage to delivery.

> **Unofficial.** Independent study of a publicly released style. Not affiliated with, endorsed by or checked by DOAC or anyone who works there. No DOAC frame, clip, audio, thumbnail, font file or transcript is included. DOAC logos and wordmarks are described, not reproduced. Trademarks belong to their owners. Read [DISCLAIMER.md](DISCLAIMER.md).

## Why this exists

Most "make it like X" guides are opinion. This one is a ledger: **467 rules**, each with an id, an evidence tier (A, B or C), a basis (Measured, Insider, Outside analysis, Outside rebuild, Reader inference, Craft default), the public video id and timestamp it came from, and the conditions where it fails. It was built from:

- 8 DOAC trailer openings (2022-03 to 2026-10) measured frame by frame: cuts, captions, colours, graphics, loudness;
- 1 full episode, 2 Clips-channel clips, 2 vertical Shorts, and metadata plus thumbnails for 8 episodes;
- 10 public sources (interviews with DOAC's trailer lead and outside editors' tutorials), every transcript read in full, kept apart by how far each can be trusted.

Where the evidence stops, the playbook says so ([gaps](docs/18-glossary-and-sources.md)) and labels adaptations (carousels, vertical re-edits, some workflow advice) as craft defaults, not DOAC fact.

## Start here by goal

One row per job. Read the playbook first (steps, numbers, checks), open the skill when an AI agent does the work, and use the chapter when you want the full evidence.

| your job | playbook | skill | chapter |
|---|---|---|---|
| a cold-open trailer (16:9) | [trailer-16x9](playbooks/trailer-16x9.md) | [doac-trailer-16x9](skills/doac-trailer-16x9/SKILL.md) | [05 Cold-open trailer](docs/05-cold-open-trailer.md) (a short interview: [Trailers for shorter interviews](docs/05-cold-open-trailer.md#trailers-for-shorter-interviews)) |
| a full episode | [episode-16x9](playbooks/episode-16x9.md) | [doac-episode-body](skills/doac-episode-body/SKILL.md) | [12 Full episode](docs/12-full-episode.md) |
| Clips-channel clips (16:9) | [clips-16x9](playbooks/clips-16x9.md) | [doac-clips-16x9](skills/doac-clips-16x9/SKILL.md) | [13 Clips and shorts](docs/13-clips-and-shorts.md) |
| vertical shorts (three from one episode) | [shorts-9x16](playbooks/shorts-9x16.md) | [doac-shorts-9x16](skills/doac-shorts-9x16/SKILL.md) | [13 Clips and shorts](docs/13-clips-and-shorts.md) |
| a carousel from a quote | [carousels](playbooks/carousels.md) | [doac-carousels](skills/doac-carousels/SKILL.md) | [07 Captions and typography](docs/07-captions-typography.md), [14 Packaging](docs/14-thumbnails-titles-packaging.md) |
| thumbnail, title, description | [thumbnails](playbooks/thumbnails.md) | [doac-packaging](skills/doac-packaging/SKILL.md) | [14 Thumbnails, titles, packaging](docs/14-thumbnails-titles-packaging.md) |
| finding the story and the hook | [script-and-quote-harvesting](playbooks/script-and-quote-harvesting.md) | [doac-story-harvest](skills/doac-story-harvest/SKILL.md) | [04 Pre-edit story work](docs/04-pre-edit-story-work.md) |
| sound and music | [sound-design-and-style](playbooks/sound-design-and-style.md) | [doac-sound-design](skills/doac-sound-design/SKILL.md) | [10 Sound](docs/10-sound.md) |
| colour grade | [colour-grading](playbooks/colour-grading.md) | [doac-colour-look](skills/doac-colour-look/SKILL.md) | [11 Colour and look](docs/11-colour-and-look.md) |
| captions, graphics, B-roll | [captions-and-typography](playbooks/captions-and-typography.md), [graphics-and-components](playbooks/graphics-and-components.md), [broll-and-archive](playbooks/broll-and-archive.md) | [doac-captions-typography](skills/doac-captions-typography/SKILL.md), [doac-graphics-components](skills/doac-graphics-components/SKILL.md), [doac-broll-archive](skills/doac-broll-archive/SKILL.md) | [07](docs/07-captions-typography.md), [08](docs/08-graphics.md), [09](docs/09-broll-stills-archive.md) |
| QA before you ship | [qa-and-review](playbooks/qa-and-review.md) | [doac-qa](skills/doac-qa/SKILL.md) | [16 QA checklist](docs/16-qa-checklist.md) |
| export and delivery | [export-and-delivery](playbooks/export-and-delivery.md) | [doac-export-delivery](skills/doac-export-delivery/SKILL.md) | [15 Export and delivery](docs/15-export-delivery.md) |
| a new overlay component | [graphics-and-components](playbooks/graphics-and-components.md#extending-the-library) | [doac-graphics-components](skills/doac-graphics-components/SKILL.md) | [CONTRIBUTING.md](CONTRIBUTING.md), [design/DESIGN.md](design/DESIGN.md) |
| a whole production, many jobs | [production-process](playbooks/production-process.md) | [doac-orchestrator](skills/doac-orchestrator/SKILL.md) | [process/AGENTIC-PROCESS.md](process/AGENTIC-PROCESS.md) |

## What is inside

| folder | what it is |
|---|---|
| [`docs/`](docs/00-start-here.md) | The master SOP: 18 chapters from format overview to QA, with steps, decision tables, checks and common mistakes. **Start at [docs/00-start-here.md](docs/00-start-here.md).** |
| [`reference/`](reference/RULE-INDEX.md) | The eight rule ledgers (467 rules) and a generated [rule index](reference/RULE-INDEX.md) |
| [`playbooks/`](playbooks/README.md) | Task-shaped runbooks: 16:9 trailer, episode, clips, 9:16 shorts, carousels, thumbnails, script and quote harvesting, production process, editing process, zoom-ins and punch-ins, colour grading, sound design and style, B-roll and archive, captions and typography, graphics and components, QA and review, export and delivery, the 9:16 trailer, recipes |
| [`skills/`](skills/README.md) | 17 installable Claude Code skills (orchestrator, ingest, story harvest, trailer, cutting, captions, graphics, B-roll, sound, colour, episode, clips, shorts, carousels, packaging, export, QA) |
| [`agents/`](agents/README.md) | 17 subagent definitions (orchestrator through evidence, completeness and leak/licence auditors) |
| [`examples/`](examples/README.md) | Index of the worked examples: a fictional episode through every pipeline file, component previews, measured-opening tables |
| [`process/`](process/AGENTIC-PROCESS.md) | The agentic process A to Z: 16 stages, 6 human gates, hand-off schemas, a worked example, a validator |
| [`components/`](components/registry.json) | The overlay component library: HTML/CSS/JS components that render to PNG frames, each with a props schema, sample, preview and its own QA checks |
| [`design/`](design/DESIGN.md) | The design system: [tokens](design/tokens.json), [principles](design/DESIGN.md) and the [visual reference](design/design-reference.html) every component appears in |
| [`qa/`](qa/) | Machine QA: trailer metrics, design checker, coverage gate, repo health, leak scan |
| [`tools/`](tools/) | Transcript normaliser, quote harvester, shot measurer, caption face-clearance check, font fetcher, preview renderer, index builders |
| [`research/`](research/) | Source index, corrections and open gaps |

## The style in ten lines (trailer, 2025-26 look)

Numbers are the measured profile of the 2025-26 look ([the three looks](docs/01-format-overview.md#the-three-looks)); the tier of each is in [docs/00](docs/00-start-here.md), and the difference between a measured range, a target and a QA fail band is in [Targets, measured ranges and QA fail bands](docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands).

1. Open on the guest, speaking, in frame 1 (6 of 8 openings; never B-roll, an anchor or an announcer first).
2. 99.6-135.4 s of picture (mean 116 s); count to the last picture frame.
3. Name the guest 11-24 s in after a claim hook; 36-41 s in after a value or demo hook.
4. 5-9 shots per 10 s, median shot 1.0-1.4 s, slowing in the last 30 s.
5. Captions beside the face, never over it; the payload word 2-3x the connectives; white speaker; the one emotional or friction word of a stack in red, using one red shade (one colour token) for the whole episode and at most one or two red words per stack; amber interviewer; green for hope and money.
6. Every B-roll shot pictures a spoken word; non-interview material is 25-50% of the trailer.
7. One moment of value the viewer could keep; withhold at least one item.
8. Near silence (0.2-2.7 s at the name pivot; [defined once](docs/00-start-here.md#near-silence-defined-once)) before the name hit; music genre chosen first.
9. End on an open loop, hard cut to black on a sub-bass hit, black for 3-5 s.
10. About -15 LUFS integrated, true peak at or below -0.5 dBTP ([peak, true peak and sample peak](docs/00-start-here.md#peak-true-peak-and-sample-peak)).

Items 8 to 10 are inferred from loudness levels of YouTube copies; nobody listened to the audio. The loudness figure is measured on the 150 s opening file (trailer plus host message, -14.8 to -15.9 LUFS); the trailer picture alone reads -15.1 to -16.0 (see [docs/10](docs/10-sound.md) and [qa/trailer_calibration.json](qa/trailer_calibration.json)). Items 2, 4, 8 and 9 carry the rule ids R-TRL-01, R-CUT-01, R-SND-07 and R-TRL-48 to R-TRL-54.

## Quick start

Prerequisites, step by step. Nothing here is installed for you.

| you need | for | note |
|---|---|---|
| Python 3.9+ | every script | standard library only, apart from the two optional packages below |
| `ffmpeg` and `ffprobe` on your PATH | `qa/doac_qa.py`, `tools/measure.py`, component previews on a video plate, the synthetic test clip below | |
| Google Chrome or Chromium | `components/_lib/render.py` (components are HTML rendered to PNG) | |
| a network connection | `tools/fetch_fonts.py` only (downloads open-licence fonts from the google/fonts repository). `python3 tools/fetch_fonts.py --dry-run` lists what it would fetch and writes nothing | no font file ships in this repository |
| Pillow (`pip install pillow`) | the shot-sheet JPEGs of `tools/measure.py`; without it every number is still measured and the sheets are skipped | optional |
| OpenCV (`pip install opencv-python`) | `tools/caption_clear.py`, the only automatic proof that captions stay off faces | optional |
| a finished trailer file | step 3 below | **no sample video ships** (no DOAC media is distributed). Use your own trailer, or the synthetic clip below to check that the tool runs |

`git clone <this-repo>` below is a placeholder: replace `<this-repo>` with the clone address shown on this repository's page (the "Code" button on GitHub), or download the ZIP from the same button, unzip it and `cd` into the folder. Run every command from that folder (the repository root).

```bash
git clone <this-repo> && cd <this-repo>
export DOAC_PLAYBOOK="$PWD"          # used by the installed skills to find tools/, qa/, components/, process/

# 1. Open-licence stand-in fonts (nothing ships in the repo; needs network)
python3 tools/fetch_fonts.py

# 2. Render a component to a PNG (preview on a synthetic plate)
python3 components/_lib/render.py word-stack-caption --t 1.5 --out out/caption.png

# 3. Run the machine QA on a finished trailer (your own file)
python3 qa/doac_qa.py my-trailer.mp4 --mode current --thr 0.06 --out report.json   # --thr 0.06 only for a one-camera edit; multi-camera: leave the default 0.30

# 4. Check an overlay plan against the component library and design tokens
python3 qa/check_design.py process/examples/overlays.json

# 5. Repo health (links, rule ids, front matter, leaks, components)
python3 qa/check_repo.py
```

**No trailer yet? Make a synthetic test clip** (20 s of test pattern and a tone, no real content) to prove step 3 runs:

```bash
mkdir -p out && ffmpeg -y -f lavfi -i "testsrc2=size=1920x1080:rate=25" -f lavfi -i "sine=frequency=220:sample_rate=48000" -t 20 -pix_fmt yuv420p -c:v libx264 -c:a aac out/test-trailer.mp4
python3 qa/doac_qa.py out/test-trailer.mp4 --mode current --thr 0.06 --out out/report.json
```

The synthetic clip is one 20 s shot with no black ending, so the report FAILs length, shot rate, ending and loudness and the script exits 1 (it exits 0 only if no hard check fails; `--no-fail-exit` always exits 0). That is the expected result: it shows what a failing report looks like. What to do with a real FAIL is in [docs/16-qa-checklist.md](docs/16-qa-checklist.md) ("when a QA check fails"). `--thr 0.06` is for one-camera edits whose cuts are crop changes; for a multi-camera cut leave it at the default 0.30.

Other starting points that need no video: `python3 process/validate.py` (checks every schema against its worked example), `python3 qa/check_design.py --self-test`, and `python3 tools/harvest_quotes.py tools/sample/words.sample.json --top 5` (a fictional transcript).

## Using it with AI agents (Claude Code)

```bash
mkdir -p "$HOME/.claude/skills" "$HOME/.claude/agents"
cp -R skills/doac-* "$HOME/.claude/skills/"                  # the 17 skills (not skills/README.md)
for f in agents/*.md; do                                      # the 17 subagents (not agents/README.md)
  [ "$(basename "$f")" != README.md ] && cp -n "$f" "$HOME/.claude/agents/"
done
export DOAC_PLAYBOOK=/path/to/this/repository                 # put this line in your shell profile
```

Only the 17 `doac-*` skill folders and the 17 agent files are copied. `skills/README.md` and `agents/README.md` are indexes, not skills or agent definitions (the agents index has no `name` in its front matter), so they are left out. `cp -n` never overwrites an agent of the same name that you already have. Start a new session so they load. Both sub-READMEs repeat these commands ([skills/README.md](skills/README.md), [agents/README.md](agents/README.md)).

**Where the scripts are.** The skills call scripts and read files by repository-relative paths (`tools/`, `qa/`, `process/`, `components/`, `design/`, `reference/`). Once a skill is copied into your Claude Code skills folder (inside the `.claude` folder of your home directory), those paths no longer resolve from the skill's own folder, so either start the session from the repository root (`cd /path/to/repo && claude`) or set `DOAC_PLAYBOOK` to the repository path and let the skill call scripts as `python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" ...` (each skill's tools section shows its commands that way). Keep each production's files in their own project folder and pass that folder to the scripts.

Then ask for the job in plain words ("cut a 16:9 trailer from this interview", "turn this episode into three vertical shorts", "build a carousel from this quote"). `doac-orchestrator` asks only what it cannot infer (deliverable, era, episode type, footage, aspect ratios), then follows [process/AGENTIC-PROCESS.md](process/AGENTIC-PROCESS.md): story work first, then dialogue, B-roll, graphics, sound, look, render, QA, packaging, delivery, with a human decision at each of the six gates. Agents plan and judge; scripts do the bulk work (transcript clean-up, cut maths, loudness, QA) to keep cost down.

## How QA works

| check | file | what it enforces |
|---|---|---|
| trailer metrics | [qa/doac_qa.py](qa/doac_qa.py) | length, shot rate, ending on black, loudness, true peak, frame rate, voice on frame 1, boom and silence beats, calibrated on 8 real openings ([numbers](qa/trailer_calibration.json)) |
| design | [qa/check_design.py](qa/check_design.py) | every overlay validates against its component's schema, tokens and `check.py` (payload scale, red count, durations, era and format restrictions, face clearance) |
| coverage gate | [qa/coverage.py](qa/coverage.py) | every component, shot, sound class, colour step and packaging item has a written USE or SKIP with a reason code before anything renders |
| repo | [qa/check_repo.py](qa/check_repo.py) | links, front matter, rule ids exist, no private references, every component complete (it also refreshes `components/registry.json`) |
| manual | [docs/16](docs/16-qa-checklist.md) | the checklist only a person watching and listening can tick |

**Which `--mode` for which look.** The script has two modes: `current` fits the 2025-26 look and the 2024 look (the one measured 2024 file, 89.0 s, fails only the length check there; write the one-line reason) and `legacy` fits the 2022 look. The table is in [The three looks](docs/01-format-overview.md#the-three-looks). The bands are alarms set around eight openings, not targets ([why they differ](docs/00-start-here.md#targets-measured-ranges-and-qa-fail-bands)); a FAIL is a prompt to look, and [docs/16](docs/16-qa-checklist.md#when-a-qa-check-fails) says what to change.

**The design reference.** Open [design/design-reference.html](design/design-reference.html) in any web browser (double-click it, or `open design/design-reference.html` on macOS): one page with every component, its sample frames and the colour, type and safe-zone tokens, to compare your own frames against. It is generated, not hand-edited: [design/tokens.json](design/tokens.json) and each component folder are the source, and `python3 tools/build_design_reference.py` rebuilds the page (images load from `components/*/preview*.png`, so keep the folder layout). QA does not read the HTML; `qa/check_design.py` reads the tokens and each component's `check.py`.

**`qa/check_repo.py` is not read-only.** It runs `tools/build_registry.py`, which rewrites [components/registry.json](components/registry.json) from the component folders. The result is deterministic, so a clean checkout shows no change, but do not be surprised by a modified file after running it.

## Evidence tiers

| tier | meaning |
|---|---|
| **A** | measured on real DOAC footage in two or more files, or measured and stated by the insider |
| **B** | one opening or episode measured, an insider claim with consistent measurement, or an outside claim with evidence |
| **C** | craft default, inference or unevidenced claim: not DOAC evidence |

One insider appears in four interviews and counts as **one** witness. Outside tutorials are rebuilds, never DOAC practice. No retention, click or revenue data exists in any source, so no rule claims to drive views. Audio findings are inferred from loudness levels and were not heard. See [docs/18](docs/18-glossary-and-sources.md).

<!-- nav:start -->
## Navigation: every hub, playbook, skill and agent

Hubs: [Start here (docs/00)](docs/00-start-here.md) | [Skills index](skills/README.md) | [Playbooks index](playbooks/README.md) | [Agents index](agents/README.md) | [Agentic process A to Z](process/AGENTIC-PROCESS.md)

Playbooks (19): [broll-and-archive](playbooks/broll-and-archive.md), [captions-and-typography](playbooks/captions-and-typography.md), [carousels](playbooks/carousels.md), [clips-16x9](playbooks/clips-16x9.md), [colour-grading](playbooks/colour-grading.md), [editing-process](playbooks/editing-process.md), [episode-16x9](playbooks/episode-16x9.md), [export-and-delivery](playbooks/export-and-delivery.md), [graphics-and-components](playbooks/graphics-and-components.md), [production-process](playbooks/production-process.md), [qa-and-review](playbooks/qa-and-review.md), [recipes](playbooks/recipes.md), [script-and-quote-harvesting](playbooks/script-and-quote-harvesting.md), [shorts-9x16](playbooks/shorts-9x16.md), [sound-design-and-style](playbooks/sound-design-and-style.md), [thumbnails](playbooks/thumbnails.md), [trailer-16x9](playbooks/trailer-16x9.md), [trailer-9x16](playbooks/trailer-9x16.md), [zoom-ins-and-punch-ins](playbooks/zoom-ins-and-punch-ins.md)

Skills (17): [doac-broll-archive](skills/doac-broll-archive/SKILL.md), [doac-captions-typography](skills/doac-captions-typography/SKILL.md), [doac-carousels](skills/doac-carousels/SKILL.md), [doac-clips-16x9](skills/doac-clips-16x9/SKILL.md), [doac-colour-look](skills/doac-colour-look/SKILL.md), [doac-cutting-and-zooms](skills/doac-cutting-and-zooms/SKILL.md), [doac-episode-body](skills/doac-episode-body/SKILL.md), [doac-export-delivery](skills/doac-export-delivery/SKILL.md), [doac-graphics-components](skills/doac-graphics-components/SKILL.md), [doac-ingest-and-prep](skills/doac-ingest-and-prep/SKILL.md), [doac-orchestrator](skills/doac-orchestrator/SKILL.md), [doac-packaging](skills/doac-packaging/SKILL.md), [doac-qa](skills/doac-qa/SKILL.md), [doac-shorts-9x16](skills/doac-shorts-9x16/SKILL.md), [doac-sound-design](skills/doac-sound-design/SKILL.md), [doac-story-harvest](skills/doac-story-harvest/SKILL.md), [doac-trailer-16x9](skills/doac-trailer-16x9/SKILL.md)

Agents (17): [broll-researcher](agents/broll-researcher.md), [caption-designer](agents/caption-designer.md), [carousel-designer](agents/carousel-designer.md), [colour-advisor](agents/colour-advisor.md), [completeness-auditor](agents/completeness-auditor.md), [cut-planner](agents/cut-planner.md), [evidence-auditor](agents/evidence-auditor.md), [graphics-designer](agents/graphics-designer.md), [independent-reviewer](agents/independent-reviewer.md), [leak-and-licence-auditor](agents/leak-and-licence-auditor.md), [orchestrator](agents/orchestrator.md), [packaging-strategist](agents/packaging-strategist.md), [qa-gate](agents/qa-gate.md), [shorts-adapter](agents/shorts-adapter.md), [sound-designer](agents/sound-designer.md), [story-editor](agents/story-editor.md), [transcript-analyst](agents/transcript-analyst.md)

Also: [examples](examples/README.md), [research](research/README.md), [fonts](fonts/README.md), [design system](design/DESIGN.md), [example coverage table](process/examples/COVERAGE.md), [components](components/registry.json), [QA scripts](qa/doac_qa.py), [tools](tools/measure.py)
<!-- nav:end -->

## Contributing, licence, credits

See [CONTRIBUTING.md](CONTRIBUTING.md). Code is MIT; documentation is CC BY 4.0 ([LICENSE](LICENSE)). The public sources the evidence rests on are listed with their video ids in [docs/18-glossary-and-sources.md](docs/18-glossary-and-sources.md); thanks to the creators who explained their craft in public.
