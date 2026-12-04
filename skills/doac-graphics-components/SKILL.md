---
name: doac-graphics-components
description: "Graphics layer for a DOAC-style edit using the components/ library and design/ tokens. Use when the user says: add the name card, ident, lower third, quote card, number graphic, numbered list, mosaic, letterbox, dictionary card, flash cut, split screen, end card, sponsor bar, brand card, transitions, light leak, render this component, which graphic should I use. Covers hard cuts by default, ident styles by situation, flashes 0.04-0.16 s, and the registered components."
title: "Skill: doac-graphics-components (idents, cards, transitions, component rendering)"
summary: "Plan and render graphics: default to hard cuts, pick the ident style for the hook type, use number and list cards only where the content is the list, quote cards, letterbox for actors only, flashes and leaks, split screens, and the end of the trailer, drawing each from the registered components and checking them with check_design.py and coverage.py."
status: "working draft, unofficial independent study"
evidence tier mix: "Ident timing, flashes, transitions, letterbox rule and no-lower-third rule are A. Individual ident designs, quote and headline cards, number glow and split screens are mostly B (single clip each). Component layouts and stand-in fonts are craft defaults (C); outside effect rebuilds are tier C."
---

# doac-graphics-components

Distils chapter [08 Graphics](../../docs/08-graphics.md) and design tokens in [`../../design/tokens.json`](../../design/tokens.json) and [`../../design/DESIGN.md`](../../design/DESIGN.md). Agent role: graphics-designer (graphics part of `overlays.json`, merged by the caption-designer; stage 6). Text styling is in [doac-captions-typography](../doac-captions-typography/SKILL.md). Playbook: [graphics-and-components](../../playbooks/graphics-and-components.md).

## Registered components (all 28)

[`../../components/registry.json`](../../components/registry.json) is the source of truth (28 components; `python3 tools/build_registry.py` rebuilds it, and `qa/check_repo.py` does so every time it runs). Every component folder has a README (use it when, do not use it when), `props.schema.json`, `sample.props.json`, a preview and a `check.py`.

| group | components |
|---|---|
| captions and text on the picture | [word-stack-caption](../../components/word-stack-caption/), [host-question-caption](../../components/host-question-caption/), [number-display](../../components/number-display/), [quote-card](../../components/quote-card/), [dictionary-card](../../components/dictionary-card/), [location-stamp](../../components/location-stamp/) |
| naming, branding, ident | [name-ident-card](../../components/name-ident-card/) (six variants), [lower-third-news](../../components/lower-third-news/) (news interviews only), [brand-ident-card](../../components/brand-ident-card/) (2026 end of trailer), [bumper-2022](../../components/bumper-2022/) (2022 legacy only) |
| lists and cliffhangers | [numbered-list-card](../../components/numbered-list-card/), [mosaic-redaction](../../components/mosaic-redaction/) |
| transitions, effects and frames | [flash-cut](../../components/flash-cut/), [light-leak-flash](../../components/light-leak-flash/), [strobe-pulse](../../components/strobe-pulse/), [glitch-rewind](../../components/glitch-rewind/), [split-screen-seam](../../components/split-screen-seam/), [archive-window](../../components/archive-window/), [neon-icon-overlay](../../components/neon-icon-overlay/), [letterbox-bars](../../components/letterbox-bars/) (actors and performers only) |
| episode and clip ends, sponsor reads | [end-card](../../components/end-card/) (variants: episode 9.3 s, clips 9.5 s), [sponsor-progress-bar](../../components/sponsor-progress-bar/) |
| thumbnails (stills, 1280x720) | [thumbnail-address](../../components/thumbnail-address/), [thumbnail-quote](../../components/thumbnail-quote/); see [doac-packaging](../doac-packaging/SKILL.md) |
| carousel slides (stills, 1080x1350, tier C) | [carousel-hook-slide](../../components/carousel-hook-slide/), [carousel-quote-slide](../../components/carousel-quote-slide/), [carousel-list-slide](../../components/carousel-list-slide/), [carousel-cta-slide](../../components/carousel-cta-slide/); see [doac-carousels](../doac-carousels/SKILL.md) |

### Effect to component to rules

Tier is the weakest evidence under the use (A two or more files, B one file, C craft default). Full limits per effect (strobe safety, what an overlay does not draw) are in the [playbook table](../../playbooks/graphics-and-components.md#effect-to-component-to-rules); the component README holds the numbers.

| effect you want | component | rule ids and tier |
|---|---|---|
| white flash at a name reveal or pivot, 0.04-0.16 s, 0.6 s decay for a name flash; flash montage clips 0.04-0.48 s | [flash-cut](../../components/flash-cut/) | R-GFX-33, R-GFX-16, R-GFX-34, R-GFX-10, R-GFX-43, R-TRL-22; A (tint C) |
| two people at once, thin glowing white vertical line (the component draws the seam only) | [split-screen-seam](../../components/split-screen-seam/) | R-GFX-32, R-GFX-08, R-CAP-38; A (seam values C) |
| rewind or degraded-media glitch on old or digital footage | [glitch-rewind](../../components/glitch-rewind/) | R-GFX-41, R-LOOK-07, R-BRL-10, R-GFX-44; A family, B look, C values |
| light leak bridging a story into proof, about 0.4 s, one to three per trailer | [light-leak-flash](../../components/light-leak-flash/) | R-GFX-34, R-GFX-33, R-GFX-52, R-GFX-53, R-LOOK-11; B |
| strobe at an entrance or ending, 2022 look only, about 0.5 s (flash-safety note in the playbook) | [strobe-pulse](../../components/strobe-pulse/) | R-GFX-42, R-TRL-57, R-GFX-31; B |
| old archive in a soft-edged window with dust and gate marks | [archive-window](../../components/archive-window/) | R-GFX-44, R-GFX-35, R-GFX-41, R-LOOK-07, R-BRL-10, R-CAP-38; B |
| neon outline icon for an everyday stake, 1.0-1.25 s | [neon-icon-overlay](../../components/neon-icon-overlay/) | R-GFX-48, R-GFX-47, R-BRL-11; B |
| list cliffhanger: two or three readable, the rest pixelated (never blurred) | [mosaic-redaction](../../components/mosaic-redaction/) | R-GFX-22 B, R-TRL-28 A, R-GFX-47, R-CAP-38 |
| cinema bars, actor or performer only, never returning once opened | [letterbox-bars](../../components/letterbox-bars/) | R-GFX-27 to R-GFX-31; A |

If the library has no component for an effect, do not invent one silently: justify it in one line, decide USE or SKIP in the coverage table and register it ("Extending the library" in the [playbook](../../playbooks/graphics-and-components.md)); `qa/check_design.py` fails a name not in the library (R-TRL-66).

Render one component: `python3 components/_lib/render.py <component> --props my.json --size 1920x1080 --transparent --out file.png` (needs Chrome; each component README lists its props and gives the exact render commands, including the 1080x1350 carousel ones).

**See the whole system at once:** open [`../../design/design-reference.html`](../../design/design-reference.html) in a browser (every component, plus colour, type and safe-zone tokens). It is generated (`python3 tools/build_design_reference.py`); QA does not read it.

## Inputs

The captioned cut, the beat sheet with the name pivot time, the guest's name, claims and credentials, one real clip or photo per claim, the era.

## Steps

1. **Default to hard cuts.** A transition only for emphasis [A] (R-GFX-52). Keep transitions fast (0.4 s leaks, 4-12 frame blurs) [B] (R-GFX-53).
2. **Bumper: 2022 legacy only** [A] (R-GFX-01 to R-GFX-03): about 7.3 s plus 0.7 s black. None in 2024-26.
3. **Name ident [A]** (R-GFX-09, R-TRL-20, R-TRL-21): a single card of 1.4-3.7 s, or a 5.5-12 s credential sequence; the name is spoken within 2 s of the card. Land the card on a white flash of 0.04-0.16 s (0.6 s decay for a name flash) and a hit (R-GFX-16, R-GFX-33). Choose by situation: claim hook with a famous guest, three flash cuts on the spoken name (R-GFX-10 [B]); performer, a 2.76:1 window with giant caps (R-GFX-11 [B]); stage-clip name card (R-GFX-12 [B]); portrait card (R-GFX-13 [B]); less famous guest with many credentials, a 10-12 s VO ident with one proof shot per claim (R-GFX-14, R-GFX-15 [B]). Component: name-ident-card.
4. **Number and list cards.** By default none: carry numbers as large caption words [A] (R-GFX-20). A "NO.3" card only where the numbered list is the content (R-GFX-19 [B], numbered-list-card). Money or a multiplier as a glow graphic typed as the number is spoken (R-GFX-26 [B], number-display). Hide list items in a cliffhanger: pixelate so no letter is readable, show two or three items, hide the rest (R-GFX-22 [B], mosaic-redaction).
5. **Quote and headline stills [B]** (R-GFX-24, R-GFX-25): the other party's words in large white type at frame centre, guest defocused (quote-card); a headline capture with one phrase sharp and the rest blurred; evidence sharp, plate defocused [A] (R-BRL-11).
6. **Lower thirds and stamps.** No conventional name lower third in a guest-led 2024-26 trailer [A] (R-GFX-08, R-TRL-25). Exception: a news-style interview, a small amber line at the bottom from 0.0 to at least 1.3 s (lower-third-news). Place or date labels: location-stamp (R-GFX-17).
7. **Letterbox for a Hollywood actor only** [A] (R-GFX-27): a thesis letterbox closes over 1.3 s, holds, opens and never returns (R-GFX-28 [B]); never quote 2.39:1 (letterbox-bars).
8. **Flashes, leaks, dissolves, whips, effects [A]** (flashes, leaks and split screen are in the table above): photos and archive enter with a blur-resolve plus vignette (R-GFX-35); fade up from black into the host after a black beat (R-GFX-36); whip, zoom or smear 0.4-1 s between a close-up and a card (R-GFX-37); a black beat as a cut 0.15-1.0 s (R-GFX-39); drain colour on a negative beat (R-GFX-40); glitch for old or digital footage (R-GFX-41).
9. **End of trailer:** hold, hard cut to black, sub-bass hit; 2026 variant brand-ident-card after the black. Episode close: end-card (9.3 s episode, 9.5 s clips), sponsor-progress-bar for read machinery ([doac-episode-body](../doac-episode-body/SKILL.md)).
10. **Keep graphics honest** [B] (R-GFX-47): a designed graphic only when it pictures the spoken word; at most one full-graphic break of 3-5 s. Neon outline icons 1.0-1.25 s each (R-GFX-48); a photo wall for family proof (R-GFX-49).

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/components/_lib/render.py" <component> --props my.json --size 1920x1080 --transparent --t 1.0 --out out/x.png
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
python3 "$DOAC_PLAYBOOK/qa/coverage.py" init project/ && python3 "$DOAC_PLAYBOOK/qa/coverage.py" check project/
```

## Outputs

The graphics section of `overlays.json` ([schema](../../process/schemas/overlays.json)), rendered PNG or video elements, coverage rows decided.

## QA gates

`python3 qa/check_design.py overlays.json --strict` has 0 FAIL (era rules, safe zones, face clearance). `python3 qa/coverage.py init <project>`, then `check <project>`: every registered component decided USE or SKIP with a code a-e and a reason. Every graphic passes the one-line justification. Era respected (bumper only in 2022).

## Common mistakes

- A lower third on a guest-led trailer (R-GFX-08); a number card for every number (R-GFX-20).
- Letterbox for a non-actor, or letting it return (R-GFX-27, R-GFX-28).
- Transitions on every cut (R-GFX-52).
- An outside effect rebuild (robot transition, paper-rip, opening pop) or a real DOAC logo presented as DOAC's; use your own marks.

## Evidence limits

Most ident designs are one clip each. DOAC's graphics tool is unknown. Component layouts, safe zones and fonts are craft defaults (C) built to the measured rules.
