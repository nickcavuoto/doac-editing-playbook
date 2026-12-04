---
title: Components
summary: The 28 reusable overlay components (captions, cards, idents, effects, thumbnails, carousel slides): how they work, what is in a component folder, how to render one, how to add one, and what the tier labels mean.
status: stable
evidence tier mix: each component carries its own tier in its README; carousel slides are craft-default adaptations (C)
---

# Components

A component is one overlay a DOAC-style edit uses: a caption stack, a name card, a flash, a thumbnail. Each is a small web page that draws one frame from its inputs, so a render is exact and repeatable. The measured rules behind each component are in its own README and in the ledgers in [`../reference/`](../reference/RULE-INDEX.md). The colours, type classes and timings every component shares live in [`../design/tokens.json`](../design/DESIGN.md).

## How a component works

A component is a pure function of **props and time**: `props` (a JSON object) and `t` (seconds from the start of the component) go in, one frame comes out. There are no timers and no randomness, so the same props and the same `t` always draw the same pixels.

- `template.html` reads the props from the URL (`template.html?t=1.2#props=<encoded JSON>`), asks the shared runtime in `_lib/doac.js` for the design tokens, and draws.
- Times in props are seconds from the component's own start. Sizes are fractions of the frame height, so one component serves 1920x1080, 1080x1920 and 1080x1350.
- Colours and type come from the tokens (`_lib/tokens.js`, generated from `design/tokens.json`). A component never hard-codes a colour that is not a token.
- Fonts are the open-licence stand-ins in [`../fonts/README.md`](../fonts/README.md). DOAC's real families are unknown; no font file ships.
- A preview draws on a synthetic plate (a dark room with a silhouette). It is original artwork, not DOAC footage. For a real overlay set `plate` to `none` and render with a transparent background.

## Folder anatomy

```
components/
  README.md              this file
  registry.json          generated index of every component (python3 tools/build_registry.py)
  _lib/                  shared runtime: doac.js, tokens.js (generated), stack.js, fx-helpers.js,
                         ident-helpers.js, thumbnail-helpers.js, carousel-helpers.js, fonts.css, render.py
  <component-name>/
    README.md            front matter (summary, rules, tier, status), when to use, what it draws, props, render, QA hooks
    template.html        the drawing code
    props.schema.json    the props, as a JSON schema (checked by qa/check_design.py)
    sample.props.json    a valid example; also the source of the preview
    check.py             the QA hooks: encodes every numeric rule, returns FAIL or WARN lines
    preview.json         which preview images to render (props, time)
    preview*.png         rendered previews (synthetic plate)
```

## Render a component

Needs Google Chrome or Chromium (set `CHROME=/path/to/chrome` if it is not found) and `ffmpeg`.

```bash
# one preview frame from the sample props
python3 components/_lib/render.py word-stack-caption --t 1.5 --out out/caption.png

# your props, full size, transparent, every frame of the first 3 s (overlay these in your editor)
python3 components/_lib/render.py word-stack-caption --props my.json --size 1920x1080 --transparent --sequence 0:3 --fps 25 --outdir out/seq
```

`render.py --help` lists every flag. To re-render all preview images: `python3 tools/render_previews.py`. To see every component on one page, open [`../design/design-reference.html`](../design/design-reference.html) in a browser (regenerate with `python3 tools/build_design_reference.py`).

An overlay plan (which component, when, with which props) is checked by `python3 qa/check_design.py overlays.json`; see [16 QA checklist](../docs/16-qa-checklist.md).

## Add a component

1. **Find the rule first.** A component draws a measured thing. Find the rule ids in [`../reference/RULE-INDEX.md`](../reference/RULE-INDEX.md). If the thing is not measured, it is an adaptation: label it tier C and say so in its summary (the carousel slides do this). Add or correct a rule through [`../CONTRIBUTING.md`](../CONTRIBUTING.md).
2. **Copy the closest folder** and rename it in lower-kebab-case.
3. **Write the files:** `template.html` (use `_lib/doac.js`; draw from props and `t` only), `props.schema.json`, `sample.props.json` (it must validate), `check.py` and `preview.json`.
4. **`check.py` rules.** Expose `check(overlay, ctx) -> list of {sev, rule, msg}` where `sev` is FAIL or WARN. Encode every numeric rule in the README (counts, durations, scales, red words per stack, face clearance) with the rule id in each message. It must pass its own sample.
5. **README rules.** Front matter with `title`, `summary`, `status`, `rules`, `tier`. Then: use when and do not use, what it draws, a props table, the render command, the QA hooks, and a closing line that separates what is Measured from what is Craft default. Cite rule ids and reference frames by video id and time; never paste or ship DOAC images.
6. **Use only open-licence fonts and token colours.** No private names, paths or paid-library names (`python3 qa/leak_scan.py components/<name>`).
7. **Render and look.** `python3 tools/render_previews.py <name>`, then open every PNG. A preview you have not looked at is not tested.
8. **Register and test.**
   ```bash
   python3 tools/build_registry.py            # fails if a required file is missing
   python3 qa/check_design.py --self-test     # every component ships schema, sample, preview and check
   python3 tools/build_design_reference.py    # adds it to design/design-reference.html
   python3 qa/check_repo.py
   ```
9. Add a line to [`../CHANGELOG.md`](../CHANGELOG.md).

## Tier and adaptation labels

Every component README states its tier on the `tier:` line. They follow the evidence tiers of the playbook ([00 Start here](../docs/00-start-here.md#evidence-legend)):

| label | meaning for a component |
|---|---|
| A | the use and the numbers were measured in two or more DOAC files (for example the word-stack caption, measured in six of six captioned openings) |
| B | measured in one file, or an insider statement with consistent measurement; expect exceptions |
| C | craft default: the playbook's own choice where no source speaks. Never present it as DOAC practice |
| Adaptation (craft default) | a measured style carried to a format DOAC was not measured in: the four carousel slides, which translate the thumbnail and caption rules to 4:5. Measured roles are A; sizes, margins and layout are C |

Many components mix tiers (for example "A for the duration, B for the design"); the README says which part is which. Colour hex values and glow strengths are estimates from compressed video, and the type is by class: the families are stand-ins.

## The 28 components

### Captions and text on the picture

| component | what it is | tier |
|---|---|---|
| [`word-stack-caption`](word-stack-caption/README.md) | the default caption: a 1-4 line stack beside the face, built word by word, payload word 2-3x the connectives | A |
| [`host-question-caption`](host-question-caption/README.md) | the interviewer's words in host amber on the same layout as the guest | A colour and layout, B motion |
| [`dictionary-card`](dictionary-card/README.md) | definition card for a named concept: serif word, IPA, two-line definition, about 1.7 s | B |
| [`number-display`](number-display/README.md) | glowing money, multiplier or count typed digit by digit as it is spoken | B |
| [`quote-card`](quote-card/README.md) | the other party's words as large curly-quoted type beside a clip | B |
| [`numbered-list-card`](numbered-list-card/README.md) | the one-second "NO.3" card; the default is no card | B (default A) |
| [`mosaic-redaction`](mosaic-redaction/README.md) | list cards with the last items pixelated: the list cliffhanger | B |

### Idents, cards and stamps

| component | what it is | tier |
|---|---|---|
| [`name-ident-card`](name-ident-card/README.md) | six name idents (single card, flash-three, cinemascope, stage outline, portrait, credential sequence) with measured timing | A timing, B designs |
| [`brand-ident-card`](brand-ident-card/README.md) | the 2026 brand card after the trailer's black | B |
| [`lower-third-news`](lower-third-news/README.md) | the one allowed lower third, for a news-style interview only | A (no lower third in a guest trailer), B look |
| [`location-stamp`](location-stamp/README.md) | place or date label over an establishing shot, caps or typed LED stamp | A |
| [`bumper-2022`](bumper-2022/README.md) | the legacy 2022 bumper and repeat title card; never for a 2024-26 trailer | A timing, B look |
| [`end-card`](end-card/README.md) | the closing card of an episode (9.3 s) and of a Clips upload (9.5 s) | A duration, B designs |
| [`sponsor-progress-bar`](sponsor-progress-bar/README.md) | sponsor-read machinery: bottom progress bar, logo sting, typed-URL call to action, black bookends | B |

### Transitions and effects

| component | what it is | tier |
|---|---|---|
| [`flash-cut`](flash-cut/README.md) | full-frame white flash at a name reveal or section pivot, 0.04-0.16 s | A |
| [`glitch-rewind`](glitch-rewind/README.md) | the overlay half of a degraded-media "REWIND" glitch | A family, B details |
| [`light-leak-flash`](light-leak-flash/README.md) | one light-leak flash that bridges a story into proof | B |
| [`strobe-pulse`](strobe-pulse/README.md) | strobe at an entrance or an ending, or a flicker to black | B |
| [`split-screen-seam`](split-screen-seam/README.md) | the thin glowing white seam between two halves of a split screen | A |
| [`letterbox-bars`](letterbox-bars/README.md) | cinema bars for an actor or performer only | A use, B variants |
| [`archive-window`](archive-window/README.md) | old footage in a soft-edged 4:3 window with dust and gate marks | B |
| [`neon-icon-overlay`](neon-icon-overlay/README.md) | neon outline icon over a defocused guest to picture an everyday stake | B |

### Thumbnails

| component | what it is | tier |
|---|---|---|
| [`thumbnail-address`](thumbnail-address/README.md) | 1280x720 thumbnail in the "address" voice: second-person claim, one red box | A |
| [`thumbnail-quote`](thumbnail-quote/README.md) | 1280x720 thumbnail in the "quote" voice: the guest's own words, one red box | A |

### Carousel slides (4:5, adaptation)

| component | what it is | tier |
|---|---|---|
| [`carousel-hook-slide`](carousel-hook-slide/README.md) | slide 1: a near-black ground, a heavy centred claim, one red box | Adaptation (C) |
| [`carousel-quote-slide`](carousel-quote-slide/README.md) | one quoted idea in the caption word stack | Adaptation (C) |
| [`carousel-list-slide`](carousel-list-slide/README.md) | a short list that withholds the last item as a mosaic | Adaptation (C) |
| [`carousel-cta-slide`](carousel-cta-slide/README.md) | the last slide: a generic ask, a handle pill, a swipe row | Adaptation (C) |

The machine-readable version of this list, with each component's rules, tier and status, is [`registry.json`](registry.json) (generated). Which components a given edit uses is decided in the coverage gate (`qa/coverage.py`): every component gets an explicit USE or SKIP before anything heavy renders, and a built component with no decision counts as USE.
