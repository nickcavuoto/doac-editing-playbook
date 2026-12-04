# Changelog

All notable changes to this repository are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/): documentation and rule changes that alter a number or a decision table are minor or major; wording fixes are patches.

Rule ids (`R-XXX-NN`) are stable. A rule that is corrected keeps its id and gets a line here.

## [Unreleased]

### Fixed
- `tools/harvest_quotes.py` and `tools/transcript_tools.py` now accept both word-file formats (the raw `text/start/end` format and the `process/` format with `t0`/`t1`), auto-detect which one they were given, and exit with a message that names the expected formats instead of a traceback. Both have `--help` with a runnable example.
- `tools/measure.py` imports Pillow lazily. Without Pillow every measurement is still written and only the shot-sheet JPEGs are skipped, with a printed note. Added `--help`.
- `tools/fetch_fonts.py` has `--help`, `--dry-run` (lists URLs, no network) and exits non-zero when any download fails. `--help` states that the script needs network access.
- `qa/doac_qa.py` has proper `--help` (including `--thr`), a clear error for a missing file, a file without audio or video, or missing `ffmpeg`/`ffprobe`, and exits 1 when any hard check FAILs (`--no-fail-exit` restores exit 0). The peak line is now labelled for what ffmpeg measured (true peak, dBTP; ffmpeg prints the unit as dBFS). Thresholds and the other checks are unchanged.
- `components/_lib/render.py` writes its scratch files to a private temporary directory and always removes it, including when Chrome fails or times out, so no `.wrap.html` or `.raw.png` file can be left in a component folder.
- `qa/leak_scan.py` skips paths matched by the repository's `.gitignore` and accepts a list of paths to scan.

### Added
- `tools/sample/words.sample.json`: a small fictional raw transcript (invented text, no real people) so the quote-harvesting flow can be tried without your own footage.

## [1.0.0] - 2026-12-03

First public release.

### Added
- **Rules.** 467 rules in eight ledgers under `reference/`, each with an id, an evidence tier (A, B or C), a basis (Measured, Insider (single witness), Outside analysis, Outside rebuild, Reader inference, Craft default), the public video id and timestamp it came from, and the conditions where it fails. Generated rule index and `rules.json`.
- **Master SOP.** 18 chapters in `docs/`, from format overview to QA, with numbered steps, decision tables, checks and common mistakes, plus glossary, sources and a numbered list of open gaps.
- **Playbooks.** 19 task-shaped runbooks in `playbooks/`: 16:9 trailer, episode, clips, 9:16 shorts, 9:16 trailer, carousels, thumbnails, script and quote harvesting, production process, editing process, zoom-ins and punch-ins, colour grading, sound design and style, B-roll and archive, captions and typography, graphics and components, QA and review, export and delivery, recipes.
- **Skills.** 17 installable Claude Code skills in `skills/` (orchestrator, ingest, story harvest, trailer, cutting, captions, graphics, B-roll, sound, colour, episode, clips, shorts, carousels, packaging, export, QA).
- **Agents.** 17 subagent definitions in `agents/`, from orchestrator to the evidence, completeness and leak and licence auditors.
- **Components.** 28 overlay components in `components/` (HTML, CSS and JS that render to PNG frames), each with a props schema, a sample, a preview and its own `check.py` that encodes the numeric rules; a component registry; a headless-Chrome renderer.
- **Design system.** Design tokens, design principles and a visual reference page in `design/`.
- **QA stack.** `qa/doac_qa.py` (trailer metrics calibrated on eight measured openings), `qa/check_design.py` (overlay design checker with self-test), `qa/coverage.py` (coverage gate), `qa/check_repo.py` (links, front matter, rule ids, leaks, components) and `qa/leak_scan.py`.
- **Process.** The agentic process in `process/`: 16 stages and 6 human gates (G0 brief, G1 story plan, G2 coverage, G3 pre-render, G4 final QA, G5 delivery), hand-off JSON schemas, worked examples and `process/validate.py` with a mutation self-test.
- **Tools.** Transcript normaliser, quote harvester, shot measurer, caption face-clearance check, font fetcher, preview renderer and index builders in `tools/`.
- **Examples** of a fictional episode through every pipeline file, component previews and measured-opening tables.
- `LICENSE` (MIT for code, CC BY 4.0 for documentation), `DISCLAIMER.md` (unofficial, independent study; no DOAC media, fonts or transcripts included) and `CONTRIBUTING.md`.

[Unreleased]: ../../compare/v1.0.0...HEAD
[1.0.0]: ../../releases/tag/v1.0.0
