---
title: Leak and licence audit
summary: What was checked before publication, every finding, how it was fixed, and the decisions left for the repo owner.
status: complete for the state of the repo on the audit date; re-run the scans before each release
evidence tier mix: not applicable (repository hygiene, not DOAC evidence)
---

# Leak and licence audit

Scope: everything in the repo except the gitignored `.build/` folder. Method: scripted scans (`qa/leak_scan.py`, `qa/check_repo.py`), regex sweeps in Python, a read of every licence and notice file, and a manual read of the font, tools and component library code.

## 1. Result

| check | result |
|---|---|
| `python3 qa/leak_scan.py .` | 0 hits |
| `python3 qa/check_repo.py` | 128 markdown files, 0 problems |
| Files audited | 463 (96 PNG, the rest md, json, html, js, css, py, txt) |
| Emails, phone numbers, API-key shapes, absolute local user, drive and home-folder paths | 0 |
| Private project, client, drive and tool names | 0 (owner-private list kept in gitignored `qa/private-patterns.txt`) |
| PNG metadata chunks (tEXt, iTXt, zTXt, eXIf) | 0 in 96 files |
| Font files, DOAC frames, clips, audio, thumbnails | 0 shipped |
| Longest verbatim transcript run | 12 words (limit: under 15) |
| Scratch files with local paths (`*.wrap.html`, `*.raw.png`) | none present, now gitignored |

## 2. Findings and fixes

### 2.1 Private references (area 1)

| id | finding | fix |
|---|---|---|
| L-01 | `qa/leak_scan.py` embedded the full list of banned private names, so publishing it would have leaked every name it was meant to catch. | Rewrote it with generic checks only (local paths, emails, phones, key shapes, chat or drive share URLs, image file names and local-file URLs in docs, PNG metadata chunks, unexpected binaries, leftover wrap files). It now loads an optional owner-private list from `qa/private-patterns.txt`, which is gitignored. A public template ships as `qa/private-patterns.example.txt`. |
| L-02 | Rule tables and docs named private screenshot files (`*.jpg`) and used frame parentheticals that pointed at the private folder. | Removed them. Frames are cited as "Reference frame: <source id> at <time>" only. |
| L-03 | Private working-note file paths, first-person wording and per-item working ids in rule bases. | Replaced with neutral labels: clip, short, thumbnail, title, description and chapter measurement, and upload metadata. |
| L-04 | `docs/18-glossary-and-sources.md` and a few chapters said "research notes". | Reworded to transcript and corrections wording (7 places in doc 18, plus doc 03, 04, 05, 07, 12, 13, 17, `playbooks/recipes.md`, `research/frame-index.md`, `skills/doac-colour-look/SKILL.md`). |
| L-05 | A rule explained a transcript habit by naming a reader. | Rewrote: transcripts sometimes label the guest with the host's first name; read those lines as the insider's. |
| L-06 | Scratch render files (`.wrap.html`, `.raw.png`) contain absolute local paths while a render runs. | Confirmed none remain. Added both patterns to `.gitignore` and to the scan. |

### 2.2 Quotes (area 2)

- About 35 spoken quotes of six words or more were paraphrased. One short quote is kept per source, each under 15 words, in quotation marks, with the source id (for example 4xBk, DeDV, IT2, mkpt).
- `reference/rules.json` and `reference/RULE-INDEX.md` were re-synced by hand with the edited tables (R-FMT-05, R-ING-10, R-STO-07, R-STO-20, R-QA-03 were the five that differed). The JSON now equals the markdown tables: 467 rules. Do not hand-edit them again; regenerate with `tools/build_rule_index.py` (see 5.1).

### 2.3 Assets and fonts (area 3)

- No DOAC media ships. All 96 PNGs are synthetic component previews with no metadata chunks.
- `.gitignore` covers `fonts/*.ttf`, `*.otf`, `*.woff*`, `.fonts-cache/`, `out/`, `.build/`, `qa/private-patterns.txt`, `*.wrap.html`, `*.raw.png`.
- `components/_lib/fonts.css` and `design/tokens.json` name only open-licence families (Inter, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue) plus generic system fallbacks. `fonts/README.md` lists the licence of each (SIL OFL 1.1; Archivo and Inter also OFL).
- L-07: R-CAP-17 named a commercial typeface as the thing to use. Rewritten to "use Inter or another open-licence heavy neo-grotesque (an outside rebuild used the commercial Neulis Sans; substitute an open face)". Synced to `rules.json` and the index.

### 2.4 Trademarks and paid libraries (area 4)

- L-08: paid music and stock library names removed from rules, recipes and the tools table. R-SND-03 now says outside tutorials name other subscription libraries that this playbook does not list. Recipes S3 and T23 and the tools table say "a licensed music library". One insider statement that names a library stays, attributed as insider tier B with its source id.
- L-09: added a trademark sentence to `DISCLAIMER.md` (logos and wordmarks are described and rebuilt generically, never reproduced; trademarks belong to their owners; names are attributions, not endorsements) and a short matching line to the README notice.
- The unofficial notice is in README, `DISCLAIMER.md` and `docs/00-start-here.md`.

### 2.5 Real people (area 5)

Removed: all staff and crew first names in R-ROL-02, R-ROL-06 and R-CLP-19; a named editor's cut in story-and-packaging; a crew first name tagged as insider in look-and-recipes; celebrity example names in two chapters; standalone first-name mentions of the host; the descriptive tag for a risque clip.

Remaining real names (all attribution or measured-subject labels):

| name | role in the repo | where | note |
|---|---|---|---|
| the insider | the insider; the one witness across 4xBk, DeDV, IT2, RRgI | 11 files, 25 mentions | Used consistently as the source label. Counts once. |
| the channel owner | channel owner who interviewed the insider (4xBk) | `docs/18` | Source index attribution |
| the second host, the host | interviewers in other insider sources | `docs/18` | Source index attribution |
| Maciej Dziuba | outside editor (tutorial source) | 2 mentions | Source index attribution |
| Oskar (Oskar's Editing Lab) | outside editor (3v4N) | `reference/look-and-recipes.md`, `docs/18` | Channel name, first name only |
| the DOAC host | DOAC host | `docs/00`, `docs/05` (host intro line, wordmark notes) | Part of one short quote of the host's own intro; see 4.4 |
| Clip and trailer subjects (McConaughey, Zelenskyy, Pearlman, Tomlinson, Greene, Hart, Adesanya, Grover) | subjects of measured openings and clips; also used as short source keys in `reference/captions-and-type.md` | rule tables, `research/measured-openings.md`, frame index | Public figures, factual labelling of what was measured |

### 2.6 Licence coherence (area 6)

- `LICENSE` (MIT for code), `DISCLAIMER.md`, `CONTRIBUTING.md` all present. Docs licence line says CC BY 4.0. The copyright holder line reads "The contributors to this repository", a placeholder; left as is (see 4.1).
- `tools/` and `components/_lib/`: standard library, headless Chrome and Pillow-style calls only; no vendored third-party code, no copied licences needed. `tools/fetch_fonts.py` downloads only from the google/fonts repository.
- L-10: `CONTRIBUTING.md` told contributors to update a `CHANGELOG.md` that does not exist. Removed that clause.

## 3. Component findings (reported, not edited)

- C2 was still writing `components/carousel-*`, so nothing under `components/` was changed on purpose.
- One accidental exception: a scripted quote pass changed one quoted phrase in `components/archive-window/README.md` into plain text. It is a one-phrase wording change with no code impact. Review it if you want that file byte-identical to C2's version.
- The 2022 bumper component mirrors the structure of DOAC's bumper (a "THE STORY OF A YOU"-style card sequence). The look is built from open fonts and original geometry, but see 4.5.
- The sponsor-progress-bar preview shows a white strip artefact on the right edge. Cosmetic, for C2.
- Component sample copy was scanned: no private names, paths or real brands beyond generic sponsor placeholders.

## 4. Decisions left for the repo owner

1. **Copyright holder.** `LICENSE` names "The contributors to this repository" as holder. Put your legal name or entity there before publishing.
2. **Quote budget.** The brief allows one short quote per source. Fragments of five words or fewer still appear in a few rules beyond one per source. Strict reading: paraphrase them. Decide whether to tighten.
3. **Names for attribution.** Keep the interviewer and editor names in `docs/18` (accurate sourcing) or switch to the channel names only. The insider is named in 11 files; swapping to a label such as "the insider" would remove the personal name entirely but loses traceability.
4. **Host name.** "the DOAC host" appears in the host intro quote and wordmark notes. Optional: replace with "the host".
5. **Bumper look-alike.** Decide whether the 2022 bumper component should be kept, reworded as a generic "story card sequence", or dropped.
6. **Sponsor brand names** and **third-party tool names** in outside recipes (for example AI image and video generators, speech-to-text tools, editing plug-ins) are descriptive and nominative. Confirm you are comfortable keeping them. Commercial software is named only as an example (DISCLAIMER).
7. **Neulis Sans** is named once as a font used by an outside rebuild. Keep (factual, labelled) or delete.
8. **Fallback system fonts** (for example Helvetica, Arial) in stacks are names only, no files. Fine to keep.
9. `README.md` shows `cp -r skills/* $HOME/.claude/skills/`. It is generic. Keep unless you do not want to reference a tool directory.

## 5. Process notes

1. `reference/rules.json` and `RULE-INDEX.md` were patched by hand because the audit was told not to run `tools/build_*.py`. Run `python3 tools/build_rule_index.py` once after the other agents finish; the output should be identical for the five rules above.
2. Before every release run `python3 qa/leak_scan.py .` with your private `qa/private-patterns.txt` in place, then `python3 qa/check_repo.py`. Never commit `qa/private-patterns.txt`.
3. Files changed by this audit (docs and QA only): `.gitignore`, `DISCLAIMER.md`, `README.md`, `CONTRIBUTING.md`, `qa/leak_scan.py`, `qa/private-patterns.example.txt`, `reference/*.md` (all eight ledgers), `reference/rules.json`, `reference/RULE-INDEX.md`, `docs/02`, `03`, `04`, `05`, `07`, `12`, `13`, `17`, `18`, `playbooks/recipes.md`, `research/frame-index.md`, `skills/doac-colour-look/SKILL.md`, and `components/archive-window/README.md` (accidental, see 3). New: `qa/private-patterns.txt` (gitignored, owner-private) and this report.
