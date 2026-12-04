---
title: "Playbook: graphics, idents and the component library"
summary: "Choose, build and check every on-screen graphic of a DOAC-style trailer or episode: when to use a name card, number card, quote card, letterbox, flash, split screen, bumper, end card or sponsor bar, which registered component draws it, how to render it, and how the design tokens and checks keep the whole package consistent."
status: "working draft, unofficial independent study"
evidence tier mix: "Ident timing, flashes, transitions, the no-lower-third rule and the letterbox rule are A. Individual ident designs, quote and headline cards, number glow, split screens and the sponsor-read machinery are mostly B (one clip or one episode each). Component layouts, stand-in fonts and hex values are C (estimates from compressed video). Outside effect rebuilds are C and are not DOAC's settings."
---

# Playbook: graphics, idents and the component library

> Unofficial independent study. DOAC's graphics are restrained: hard cuts by default, and a designed graphic only where it pictures a spoken word (R-GFX-52, R-GFX-47). The components in this repository are open re-creations from measurement, drawn in open-licence stand-in fonts; they are not DOAC assets.

**What you will make.** An `overlays.json` (schema [`../process/schemas/overlays.json`](../process/schemas/overlays.json), example [`../process/examples/overlays.json`](../process/examples/overlays.json)): every graphic as a component name, props and times, plus the rendered transparent PNG frames. Full chapter: [08 Graphics](../docs/08-graphics.md). Rules: [`../reference/graphics-and-transitions.md`](../reference/graphics-and-transitions.md). Design system: [`../design/DESIGN.md`](../design/DESIGN.md), tokens in [`../design/tokens.json`](../design/tokens.json), visual reference [`../design/design-reference.html`](../design/design-reference.html). Skill: [doac-graphics-components](../skills/doac-graphics-components/SKILL.md). Agent: [graphics-designer](../agents/graphics-designer.md).

## Step 1. Decide what the moment needs

| moment | graphic | component | rules and tier |
|---|---|---|---|
| a 2022-look opening | bumper: blur-in title, subscribe click, title dims, black; 7.3 s plus 0.7 s black | [`bumper-2022`](../components/bumper-2022/) | R-GFX-01 to R-GFX-04 [A]; never in 2024-26 (R-GFX-06) |
| naming the guest | single card 1.4-3.7 s or a credential sequence 5.5-12 s; land it on a flash or whip and a hit | [`name-ident-card`](../components/name-ident-card/) (six variants) | R-GFX-09, R-GFX-16 [A]; styles R-GFX-10 to R-GFX-15 [B] |
| the guest's name on a news-style interview | one small amber lower third from 0.0 to at least 1.3 s; in guest-led trailers there is none | [`lower-third-news`](../components/lower-third-news/) | R-GFX-08 [A], R-TRL-25 |
| a place or date | small bold caps with an arrow, or a typed LED stamp, over the establishing shot | [`location-stamp`](../components/location-stamp/) | R-GFX-17 [A] |
| a number or money | by default a large caption word; a glow numeral typed as the number is spoken only where the number is the point | [`number-display`](../components/number-display/) | R-GFX-20 [A], R-GFX-26 [B] |
| a numbered list the guest is walking through | one "NO.3" card of about 1 s, white serif over the host, only if the list matters; no other cards | [`numbered-list-card`](../components/numbered-list-card/) | R-GFX-19 [B] |
| a list that should become a cliffhanger | two or three items readable, the rest pixelated so no letter can be read | [`mosaic-redaction`](../components/mosaic-redaction/) | R-GFX-22 [B] |
| what the other party said | large white curly-quoted type at frame centre, guest defocused behind | [`quote-card`](../components/quote-card/) | R-GFX-24 [B], R-CAP-42 |
| a concept being defined | serif word, IPA, "noun phrase", two-line definition on the right | [`dictionary-card`](../components/dictionary-card/) | R-CAP-44 [B] |
| the interviewer's words | amber caption on the guest layout | [`host-question-caption`](../components/host-question-caption/) | R-CAP-28, R-CAP-46 |
| every guest talking-head stretch | the default stack | [`word-stack-caption`](../components/word-stack-caption/) | R-CAP-01 and the rules in [captions-and-typography](captions-and-typography.md) [A] |
| an actor or performer's thesis hook | cinema bars at 2.13:1 closing over 1.3 s, held, opening for good; never for a non-actor | [`letterbox-bars`](../components/letterbox-bars/) | R-GFX-27, R-GFX-30 [A], R-GFX-28 [B] |
| the end of a 2026 trailer | the brand card after the black | [`brand-ident-card`](../components/brand-ident-card/) | R-GFX-05 [B], R-TRL-59 |
| the end of an episode or clip | static end card (9.3 s episode, 9.5 s clip) | [`end-card`](../components/end-card/) | R-EPI-16, R-CLP-07, R-CLP-08 [B/A] |
| a sponsor read | progress bar along the bottom edge, logo sting, typed-URL call to action | [`sponsor-progress-bar`](../components/sponsor-progress-bar/) | R-GFX-07, R-EPI-13 [B] |

The registry [`../components/registry.json`](../components/registry.json) is the source of truth for what is built: 28 components, no gaps against the chapter. The table above covers the 16 on-screen text, ident, list and end components; the eight transition and effect components are in Step 2; the two thumbnail components (`thumbnail-address`, `thumbnail-quote`) are used by [thumbnails](thumbnails.md) and the four carousel slides (`carousel-hook-slide`, `carousel-quote-slide`, `carousel-list-slide`, `carousel-cta-slide`) by [carousels](carousels.md). Each component folder has a README (when to use, when not to, with its render commands), a props schema, a sample, a preview and a `check.py` that encodes its measured numbers. `python3 qa/check_repo.py` rebuilds `registry.json` from the folders every time it runs, so a modified registry after that command is normal.

## Step 2. Transitions, flashes and effects [A unless marked]

- Hard cut by default; a transition only for emphasis, fast and smooth so it reads as part of the scene (R-GFX-52, R-GFX-53 [B]).
- White flash cut at a name reveal or section pivot, 0.04-0.16 s, 0.6 s decay for a name flash (R-GFX-33; component [`flash-cut`](../components/flash-cut/)). Flash montage clips 0.04-0.48 s (R-GFX-43). One to three light leaks of about 0.4 s per trailer (R-LOOK-11; R-GFX-34 [B]; component [`light-leak-flash`](../components/light-leak-flash/)).
- Blur-resolve photos and archive in with a vignette and a slow push (R-GFX-35). Fade up from black into the next speaker (R-GFX-36). Whip, zoom or smear of 0.4-1 s between a close-up and a card (R-GFX-37). Black beats of 0.15-1.0 s as cuts (R-GFX-39). Drain colour on a negative beat and return it on the hopeful line (R-GFX-40).
- Split screen with a thin glowing white vertical divider for two people acting or reacting at once (R-GFX-32; component [`split-screen-seam`](../components/split-screen-seam/)). Old or degraded archive goes in a soft-edged window (R-GFX-44 [B]; component [`archive-window`](../components/archive-window/)).
- Glitch and degraded-media effects only where the footage is old or digital (R-GFX-41; component [`glitch-rewind`](../components/glitch-rewind/)). A strobe at an entrance or the end, 0.04-0.16 s alternation for about 0.5 s (R-GFX-42 [B]).
- At most one full-graphic rhythm break of 3-5 s with no person on screen (R-GFX-47 [B]).
- Two-layer transitions: change the background first and the subject a few frames later; ramp a degrade layer in after the new picture is fully visible (R-GFX-54, R-GFX-55 [C]).

### Effect to component to rules

Tier is the weakest evidence under the use (A measured in two or more files, B one file, C craft default); the component README holds the numbers.

| effect you want | component | rule ids | tier and limits |
|---|---|---|---|
| white flash at a name reveal or section pivot, 0.04-0.16 s at full, 0.6 s decay for a name flash; a one-frame white or a warm orange flash cut | [flash-cut](../components/flash-cut/) | R-GFX-33, R-GFX-16, R-GFX-34, R-GFX-10, R-TRL-22 | A for length, decay and use at a name reveal (4 of 8 openings use it); tint and the pivot decay are C |
| two people acting or reacting at once, divided by a thin glowing white vertical line | [split-screen-seam](../components/split-screen-seam/) | R-GFX-32, R-GFX-08, R-CAP-38 | A for the use and the seam; seam width, glow radius, offset and entrance are C. The component draws the seam only: you build the two halves from footage |
| a rewind or degraded-media glitch on old or digital footage (REWIND text, RGB split, scan lines, tear strips) | [glitch-rewind](../components/glitch-rewind/) | R-GFX-41, R-LOOK-07, R-BRL-10, R-GFX-44 | A for the effect family; the rewind look is one clip (B); every px and colour is C. The overlay is half the effect: pixel shift, warp, RGB split and pixelation go on the footage itself (the README lists them) |
| a light leak that bridges a story into proof, about 0.4 s | [light-leak-flash](../components/light-leak-flash/) | R-GFX-34, R-GFX-33, R-GFX-52, R-GFX-53, R-LOOK-11 | B (one 2022 clip; none in the six 2024-26 openings); one to three per trailer at most; colours are estimates (C) |
| a strobe at an entrance or an ending (two frames alternated every 0.04-0.16 s for about 0.5 s, or single black frames flickering the end to black) | [strobe-pulse](../components/strobe-pulse/) | R-GFX-42, R-TRL-57, R-GFX-31 | B (one 2022 clip); 2022 look only. The alternation is faster than the common broadcast limit of three flashes a second: keep to the measured 0.5 s, prefer a dark second frame to white, and run a flash analyser on the finished cut (the component README gives the reasoning; C) |
| old or degraded archive footage in a soft-edged window with dust and gate marks | [archive-window](../components/archive-window/) | R-GFX-44, R-GFX-35, R-GFX-41, R-LOOK-07, R-BRL-10, R-CAP-38 | B (one clip); blur-resolve entry A (R-GFX-35); bridge length, vignette and warm cast are C |
| a neon outline icon picturing an everyday stake (money, couple, house, clock), 1.0-1.25 s, hard cut in and out | [neon-icon-overlay](../components/neon-icon-overlay/) | R-GFX-48, R-GFX-47, R-BRL-11 | B (one clip); the drawings, glow and flicker are C |
| a list shown as cards with two or three readable and the rest pixelated (the cliffhanger) | [mosaic-redaction](../components/mosaic-redaction/) | R-GFX-22, R-TRL-28, R-GFX-47, R-CAP-38 | R-GFX-22 is one outside analyst's reading of one episode (B); hiding at least one item (R-TRL-28) is A. Pixelate, never blur |
| cinema bars for an actor or performer's thesis | [letterbox-bars](../components/letterbox-bars/) | R-GFX-27, R-GFX-28, R-GFX-29, R-GFX-30, R-GFX-31 | A for "actor or performer only"; variants B. Never for anyone else, never returning once opened |

If no component fits, do not hand-build one silently: justify it in one line, decide USE or SKIP in the coverage table, and register the new component (Extending the library). `qa/check_design.py` fails a component name that is not in the library (R-TRL-66).

## Step 3. Render a component

```bash
python3 tools/fetch_fonts.py                      # open-licence stand-in fonts (once)
python3 components/_lib/render.py word-stack-caption --props my.json --size 1920x1080 --transparent --t 1.5 --out out/caption.png
```

Render needs Chrome or Chromium. Each component is a pure function of time (`props + t -> one frame`), so an editor can render a frame sequence and import it as a transparent layer. Start from the component's `sample.props.json` and align times to `words.json`. Vertical (9:16) work: author at 1080x1920 and follow the safe zones in `tokens.json`. Carousel slides are rendered at 1080x1350 with `--size 1080x1350` (see [carousels](carousels.md)).

To see every component and token on one page, open [`../design/design-reference.html`](../design/design-reference.html) in a web browser. It is generated: `python3 tools/build_design_reference.py` rebuilds it from the tokens and the component folders, and it loads its images from `../components/*/preview*.png`.

## Step 4. Check

1. `python3 qa/check_design.py overlays.json` validates every overlay against its component schema, the design tokens and the component's `check.py` (payload scale, red count, durations, era and format restrictions, face clearance).
2. `python3 tools/overlays_to_captions.py overlays.json -o captions.json`, then `python3 tools/caption_clear.py video.mp4 captions.json` confirms captions avoid detected faces (format and rule: [captions-and-typography](captions-and-typography.md), Step 9).
3. Compare against [`../design/design-reference.html`](../design/design-reference.html) (open it in a browser; it is generated from the tokens and components, QA does not read it).
4. Write the one-line reason for each graphic; delete the graphic if you cannot (R-QA-02, R-CAP-49).
5. Decide USE or SKIP for every registered component in `coverage_decisions.json` (a built component defaults to USE) before rendering heavy ([`../qa/coverage.py`](../qa/coverage.py), code d means "not built or not verified").

## Extending the library

Cite the rule id and tier, or label the addition "Craft default (C)". Add tokens to `tokens.json` first (never a hard-coded hex), then build the component folder and rerun the registry and design-reference builders; a component without a `check.py` fails the self-test (see "Extending the system" in [`../design/DESIGN.md`](../design/DESIGN.md)).

## Common mistakes

- A conventional name lower third on a guest trailer (R-GFX-08).
- Letterbox on a guest who is not an actor or performer (R-GFX-30).
- Number or list cards by default instead of large caption words (R-GFX-20).
- A bumper on a 2024-26 trailer (R-GFX-06), or a graphic that pictures no spoken word.
- Reading a measured hex or a stand-in font as DOAC's own value.

## Evidence limits

Most ident designs are measured on one opening each. Hex values are means of saturated pixels from compressed video; fonts are unidentified. Outside effect rebuilds (chapter 17) are one editor's settings and are not DOAC's.

Related: [trailer-16x9](trailer-16x9.md), [captions-and-typography](captions-and-typography.md), [zoom-ins-and-punch-ins](zoom-ins-and-punch-ins.md), [episode-16x9](episode-16x9.md).
