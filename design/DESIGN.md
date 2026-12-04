---
title: Design system for DOAC-style overlays
summary: Principles, tokens, type, colour semantics, layout, motion and extension rules behind the component library; the reference QA checks against.
status: v1.0; every token cites a rule id and evidence tier
tier mix: mostly A/B (measured), some C (craft defaults, labelled)
---

# Design system for DOAC-style overlays

This is the one place that says what an overlay may look like. The machine-readable form is [`tokens.json`](tokens.json) (single source of truth, compiled to `components/_lib/tokens.js` by `tools/build_tokens.py`); the visual form is [`design-reference.html`](design-reference.html); the checks are `qa/check_design.py` plus each component's `check.py`. If a value is not in `tokens.json`, it is not part of the system.

## Seven principles (all from the rule ledgers)

1. **Justify every element.** If you cannot say in one line why a card, colour or effect is there, delete it (R-TRL-66, R-CAP-49).
2. **Colour carries meaning, never variety.** White = the speaker (R-CAP-24); one red = the friction word, one red per episode (R-CAP-25/26); amber = the interviewer (R-CAP-28); green with glow = hope, solution, money (R-CAP-27/22). Do not rotate colours for decoration.
3. **The class of typeface carries the feeling.** Heavy neo-grotesque for speech and payload words (R-CAP-16); high-contrast serif for reflective, slow words (R-CAP-20); condensed stencil for friction and effort (R-CAP-21); display numerals for numbers and money (R-CAP-22). Families are stand-ins: only the class is evidenced (R-CAP-17).
4. **Beside the face, never over it.** Stacks of 1-4 lines (5 max), 2-4 words per line, on the empty side, re-placed on every shot (R-CAP-07/08).
5. **Size is the emphasis.** The payload word is 2-3x the connectives (1.7x low, about 4x for one shout word) (R-CAP-14). Weight or colour carries emphasis only when size cannot (R-CAP-15).
6. **Motion is quiet.** Hard cuts by default (R-GFX-52). Words pop whole in one frame on the spoken word (R-CAP-33). Blur-resolve (4-12 frames) is reserved for emphasis, serif words, numbers and one-off stacks (R-CAP-35). Flashes are 0.04-0.16 s (R-GFX-33). Remove the stack on the shot cut (R-CAP-38).
7. **Say how sure you are.** Every token and component carries a tier. Craft defaults (C) are labelled so nobody mistakes them for DOAC fact.

## Tokens at a glance

| group | what | where in tokens.json | rules |
|---|---|---|---|
| colour | speaker white, friction red (and a maroon alternative), host amber, positive green (+ glow), money cyan, broad-palette accents, stamp lime, ink black, shadow | `color` | R-CAP-24..31, R-GFX-17 |
| palette modes | restrained (white, red, amber) and broad (adds green, cyan, magenta, rose) | `palette_modes` | R-CAP-29 (C) |
| type | grotesque, serif, stencil, display, mono | `type` | R-CAP-16..23 |
| scale | payload:connective 1.7 / 2.5 / 3 / 4; name ident cap height 11% | `scale` | R-CAP-14, R-GFX-10 |
| stack | 1-4 lines (5 max), 2-4 words per line, beside the face | `stack` | R-CAP-07/08 |
| motion | word pop 1 frame; blur-resolve 4-12 frames; documentary blur-in 8-10; name flash 0.04-0.16 s, decay 0.6 s | `motion` | R-CAP-33..38, R-GFX-33 |
| letterbox | 2.13:1 thesis (performers only), 2.76:1 ident window | `letterbox` | R-GFX-27..30 |
| safe zones | 16:9 and 9:16 margins (9:16 is a craft default) | `safe_zones` | C |
| shadow / glow | soft dark shadow, no outline; glow only on neon words, never on red or amber | `shadow`, `glow` | R-CAP-30/31 |

## Layout

- **Frame:** author at 1920x1080 (16:9 master) or 1080x1920 (9:16); previews render at 1280x720. Sizes are fractions of frame height so every component scales (see `components/_lib/doac.js`).
- **Stack column:** about one third of the frame wide, starting near 55-60% of frame width when the speaker is left of centre (R-CAP-09, tier B); mirror for a speaker on the right.
- **Safe zones:** keep text inside the 16:9 margins in `tokens.json`. For 9:16 keep clear of the platform's top and bottom interface (craft default, tier C).
- **Full-frame cards:** centred 3-line block over a desaturated, defocused plate, held about 1.5 s, once per piece (R-CAP-11).

## Components

Each component is a pure function of time: `props + t -> one frame`. Render with `components/_lib/render.py`; check with `qa/check_design.py`; gallery in `design-reference.html`. The registry is `components/registry.json`.

## Extending the system

1. Cite the rule (id + tier) or label the addition "Craft default (C)".
2. Add tokens to `tokens.json` (never hard-code a hex in a template), run `tools/build_tokens.py`.
3. Create the component folder (README, template, schema, sample, `check.py`, preview), run `tools/build_registry.py`, `tools/build_design_reference.py` and `qa/check_design.py --self-test`.
4. A component without a `check.py` fails the self-test: encode its numbers.

## Do not

- Do not outline body captions: use the soft drop shadow (R-CAP-30).
- Do not animate default captions by scale, slide or per-letter (R-CAP-33).
- Do not put a conventional name lower third on a guest trailer (R-GFX-08); news-style interviews are the exception.
- Do not letterbox a guest who is not an actor or performer (R-GFX-30).
- Do not present the stand-in fonts or the hex estimates as DOAC's own values.
