---
name: doac-carousels
description: "Build a swipe image carousel (1080x1350 or 1080x1920) from a DOAC-style episode. Use when the user says: make a carousel, Instagram slides, LinkedIn carousel, swipe post, quote slides, turn the episode into slides, cover slide, number slide. An adaptation: translates measured colour-meaning, thumbnail, quote-card and number-display rules to still slides. Every layout number is Adaptation (craft default), not measured on DOAC."
title: "Skill: doac-carousels (still slides, an adaptation)"
summary: "Build 5-10 slides, one idea per slide, from the episode's own words and numbers: a cover that follows the thumbnail rules, value slides from quote, number, stack, list, definition and photo types, an optional contrast slide and a closer that leaves the strongest item out. Entirely tier C as a product."
status: "working draft, unofficial independent study; Adaptation (craft default), not measured on DOAC"
evidence tier mix: "Entirely C as a product: no DOAC carousel was measured or described by any source. The inputs it translates are A and B (R-CAP-24 to R-CAP-28, R-CAP-22, R-CAP-42, R-GFX-24, R-PKG-02 to R-PKG-09, R-CAP-14). Each step names the measured rule it translates."
---

# doac-carousels

**Adaptation (craft default), not measured on DOAC.** No source measures a DOAC carousel. This skill translates measured trailer, caption and thumbnail rules to still slides so a carousel belongs to the same package. Never write "DOAC carousels use ..." or present a number below as DOAC's. Distils [carousels](../../playbooks/carousels.md). Agent role: carousel-designer (`variants/carousel-*.json`, stage 14). Needs a story sheet from [doac-story-harvest](../doac-story-harvest/SKILL.md). Tokens: [`../../design/tokens.json`](../../design/tokens.json), [`../../design/DESIGN.md`](../../design/DESIGN.md).

## Inputs

The transcript with word times (real quotes and numbers only, nothing invented), tight mid-speech guest stills and reacting host stills (R-PKG-03, R-PKG-04), your own brand mark, open-licence fonts only (Inter Black or ExtraBold, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue; never ship font files), the one moment of value and the item to hide.

## Canvas and safe zones [C]

| format | canvas | margins |
|---|---|---|
| feed carousel | 1080x1350, 4:5 | the components' defaults: sides `marginFrac` 0.08 (86 px), top `topFrac` 0.07 (95 px), bottom `bottomFrac` 0.12 (162 px, holds the swipe row) |
| story or vertical | 1080x1920, 9:16 | `safe_zones.vertical_9x16`: top 12% (230 px), bottom 22% (422 px), sides 6% (65 px) at the least; set `topFrac` 0.12, `bottomFrac` 0.22, `marginFrac` 0.08 |

Sides: aim for 8%; the components WARN under 0.08 and FAIL under 0.06 (65 px), the hard floor on both formats. **Count:** 5-10 slides = cover + 3-8 body slides (the optional contrast slide is one) + closer; the components warn outside a swipe total of 3-10 and fail outside 2-20.
sRGB; a black or near-black ground (#000000 to #120805, translated from R-PKG-02); no stroke or gradient on type.

## Steps

1. **One carousel, one claim** from the story sheet; the thumbnail and trailer promise must match (R-PKG-01).
2. **Choose 3-8 body-slide contents** from the harvest: the moment of value, a quotable line, one number, the low point, one open question. Cut anything you cannot justify in one line (R-QA-02).
3. **Write each slide from the guest's own words:** 4-8 words on the cover, at most 2 lines on a stack, one number per number slide. Asterisk swear words (R-CAP-41). Never change meaning (R-QA-09).
4. **Cover [C, translated from R-PKG-02 to R-PKG-07]:** black ground; guest face left mid-speech and host right reacting if you use two faces; the claim in white heavy grotesque, centred, 4-8 words, 2-4 lines, the largest object; exactly one red square-cornered box behind one emotional word; your brand mark top-left. Cover cap height scales the thumbnail's 14-21% of frame height: about 190-285 px on 1350 px, 270-400 px on 1920 px. The cover line is its own hook, not the episode title or the trailer's first line (R-PKG-09). Voice per episode: Title Case second person for a skill or warning, lowercase guest quote when the guest's line is the hook (R-PKG-08 [B]).
5. **Value slides (one idea each):**
   - Quote slide: the other party's words in large white curly-quoted type at centre (R-CAP-42, R-GFX-24); [`carousel-quote-slide`](../../components/carousel-quote-slide/) (source look: [`quote-card`](../../components/quote-card/)).
   - Number slide: one number in a display face, larger than its label; glow green for money or a multiplier (R-CAP-22, R-CAP-27); `carousel-quote-slide` with the number as a `number`-role word (source look: [`number-display`](../../components/number-display/)).
   - Stack slide: 1-4 lines, 2-4 words per line, payload word 2-3x the connectives, white text, one red word at most (a stricter slide default; measured limit one or two per stack) (R-CAP-07, R-CAP-14, R-CAP-25, R-CAP-26); `carousel-quote-slide` with `quoteMarks` false.
   - Numbered-list slide: no card per item by default (R-GFX-19, R-GFX-20); show two or three items and hide at least one (R-GFX-22, R-TRL-28); [`carousel-list-slide`](../../components/carousel-list-slide/) (sources: `numbered-list-card`, `mosaic-redaction`).
   - Definition slide: serif word, "noun phrase", two-line definition (R-CAP-44); no 4:5 component, so render the 16:9 [`dictionary-card`](../../components/dictionary-card/) at 1080x1350 and check by eye.
   - Photo slide: the guest's own photo in a soft frame with a vignette, never bare (R-BRL-07, R-BRL-09), with a one-line caption.
6. **Optional contrast slide (n-1):** the cost or problem, restrained: desaturate the photo, one red word (R-LOOK-06, R-TRL-37).
7. **Closer (n):** an unpaid promise: the strongest item is not on the slide; name where the answer lives; a question or incomplete line, one line only (R-TRL-28, R-STO-13); [`carousel-cta-slide`](../../components/carousel-cta-slide/).
8. **Colour meaning [A rules applied to stills]:** white is the speaker; red for the one friction word, one red shade (one colour token) for the whole carousel (R-CAP-25) and at most one or two red words per stack (R-CAP-26; one per slide is the stricter slide default); amber for the interviewer's own question (R-CAP-28); green with glow only for hope, a solution or money (R-CAP-27). Restrained palette (white, red, amber) for a heavy topic, broad for a light one (R-CAP-29 [C]). Do not rotate colours for variety.
9. **Place text on the empty side of the face;** never over eyes, mouth or face (R-CAP-08); keep inside the safe zones.
10. **Render and check.** One props file per slide, one render per slide (needs Chrome and ffmpeg; props are in each component's `props.schema.json`, start from its `sample.props.json`):
    ```bash
    D=process/examples/carousel-quote-to-6     # the finished example: six props files, overlays.json, contact-sheet.png
    python3 components/_lib/render.py carousel-hook-slide  --props $D/01-hook.props.json  --size 1080x1350 --out out/slide-01.png
    python3 components/_lib/render.py carousel-quote-slide --props $D/02-quote.props.json --size 1080x1350 --out out/slide-02.png   # 03 and 04 the same
    python3 components/_lib/render.py carousel-list-slide  --props $D/05-list.props.json  --size 1080x1350 --out out/slide-05.png
    python3 components/_lib/render.py carousel-cta-slide   --props $D/06-cta.props.json   --size 1080x1350 --out out/slide-06.png
    python3 qa/check_design.py $D/overlays.json --strict      # 6 overlays, 0 FAIL, 0 WARN
    ```
    In the plan set `"frame": [1080, 1350]` (or `[1080, 1920]`) and `"format": "9:16"`, the nearest allowed value ([how the plan is built](../../playbooks/carousels.md#from-a-quote-to-a-6-slide-carousel-worked-example)). The checker does not read the picture: open each PNG. Export PNG or JPG at 1080 px wide, sRGB, no audio; keep a layered master.
11. **Review as a swipe:** does each slide earn the next swipe, does the closer leave the strongest item out, does every element pass the one-line justification?

## From a quote to a 6-slide carousel (condensed)

Full walk-through: [carousels](../../playbooks/carousels.md#from-a-quote-to-a-6-slide-carousel-worked-example). 1 cover (`carousel-hook-slide`, the claim in three lines, the red box behind one word) -> 2 the quote in curly quotes (`carousel-quote-slide`, credit line) -> 3 the claim sharpened (stack) -> 4 one number (the `number` role) -> 5 a list with two readable items and one mosaic (`carousel-list-slide`) -> 6 the closer (`carousel-cta-slide`, the strongest item left out). Props and plan: [`process/examples/carousel-quote-to-6/`](../../process/examples/carousel-quote-to-6/). One red shade: use one red word per slide and none where the cover box already carries the red.

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/qa/check_design.py" overlays.json --strict
python3 "$DOAC_PLAYBOOK/process/validate.py" project/     # checks variants/carousel-*.json
```

## Outputs

5-10 slide images, a layered master, `variants/carousel-*.json`, a note stating the set is an adaptation and which measured rule each slide type translates.

## QA gates

Cover follows the translated thumbnail rules (dark ground, 4-8 words, one red box, no outline or glow on the claim, small brand mark); one red shade per carousel (not one red word), green only for hope or money, amber only for the interviewer; every number in a display face and larger than its label; every quote has curly quotes and a real speaker; no bare photo, no text over a face, inside safe zones; last slide does not give the strongest item; no outside-tutorial style (highlighter swipe, comic cutout) passed off as DOAC's.

## Common mistakes

- Treating this adaptation as DOAC fact.
- The episode title as the cover line (R-PKG-09).
- Rotating colours; two red shades; green for decoration (R-CAP-25 to R-CAP-27).
- Showing all list items and giving the answer on the last slide (R-TRL-28, R-QA-14).
- A real DOAC logo, host photo or episode still without rights.

## Evidence limits

Slide count, aspect, margins, sizes and the closer are craft defaults (C). The translated colour, type and quote rules were measured on video trailers, not stills.
