---
title: "Playbook: image carousels (1080x1350 and 1080x1920), an adaptation"
summary: "Build a swipe carousel from an episode using DOAC's measured colour meaning, thumbnail layout, quote-card and number rules translated to still slides. Every layout number here is an adaptation, not a DOAC measurement."
status: "working draft, unofficial independent study; Adaptation (craft default), not measured on DOAC"
evidence tier mix: "Entirely C as a product: no DOAC carousel was measured or described by any source. The inputs it translates are A and B (R-CAP-24 to R-CAP-28, R-CAP-22, R-CAP-42, R-GFX-24, R-PKG-02 to R-PKG-09, R-CAP-14). Each step names the measured rule it translates."
---

# Playbook: image carousels, an adaptation

> **Adaptation (craft default), not measured on DOAC.** No source measures a DOAC carousel. This playbook translates measured trailer, caption and thumbnail rules to still slides so that a carousel looks like it belongs to the same package. Never present any number below as DOAC's. Unofficial independent study.

**What you will make.** A set of 5-10 slides at 1080x1350 (4:5 feed) or 1080x1920 (9:16 story format), one idea per slide, built from the episode's own words and numbers, with a cover that follows the thumbnail rules and a last slide that leaves the loop open. The slide count and the closing slide are craft defaults [C]. **Count:** the total of 5-10 is a cover, 3-8 body slides (the optional contrast slide is one of them) and a closer; the components warn outside a total of 3-10 and fail outside 2-20, so 5-10 sits inside both.

**Fastest route:** four ready components draw the whole set at 1080x1350 ([`carousel-hook-slide`](../components/carousel-hook-slide/) cover, [`carousel-quote-slide`](../components/carousel-quote-slide/) quote, number and stack, [`carousel-list-slide`](../components/carousel-list-slide/) list with a hidden item, [`carousel-cta-slide`](../components/carousel-cta-slide/) closer). Follow "From a quote to a 6-slide carousel" below; the finished example is [`process/examples/carousel-quote-to-6/`](../process/examples/carousel-quote-to-6/) (six props files, `overlays.json`, `contact-sheet.png`).

Source rules translated: speaker and meaning colours (R-CAP-24 to R-CAP-28 [A]); payload word 2-3x the connectives (R-CAP-14 [A]); numbers in their own display face, glow green for money (R-CAP-22 [A]); quote card (R-CAP-42 [A], R-GFX-24 [B]); default no number card (R-GFX-20 [A]); hide at least one item (R-TRL-28 [A]); thumbnail layout (R-PKG-02 to R-PKG-07 [A]); thumbnail line is not the title (R-PKG-09 [A]); swear words asterisked (R-CAP-41 [A]). Design tokens: [`../design/tokens.json`](../design/tokens.json) and [`../design/DESIGN.md`](../design/DESIGN.md).

## Inputs

- The locked trailer or the episode transcript with word times (use the real quotes and numbers, nothing invented).
- Stills of the guest and host: tight, mid-speech guest; reacting host (R-PKG-03, R-PKG-04).
- Your own brand mark; fonts from the open-licence list: Inter (Black or ExtraBold), Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono, Bebas Neue. DOAC's real typefaces are unknown; no font file ships here.
- The story sheet ([script-and-quote-harvesting](script-and-quote-harvesting.md)): the one moment of value and the item to hide.

## Canvas and safe zones [C]

| format | canvas | margins (craft default) |
|---|---|---|
| feed carousel | 1080x1350, 4:5 | the components' defaults: sides `marginFrac` 0.08 (86 px), top `topFrac` 0.07 (95 px), bottom `bottomFrac` 0.12 (162 px, holds the swipe row) |
| story or vertical | 1080x1920, 9:16 | `safe_zones.vertical_9x16`: top 12% (230 px), bottom 22% (422 px), sides 6% (65 px) at the very least; set `topFrac` 0.12, `bottomFrac` 0.22, `marginFrac` 0.08 in the props |

One rule for the sides: aim for 8%; the components WARN under 0.08 and FAIL under 0.06 (65 px), which is the hard floor on both formats. The four carousel components are written for 4:5; for a 1080x1920 story set use the same props with the two fractions above and read the result by eye, because their sample renders were checked at 1080x1350 only. The 16:9 components (`quote-card`, `number-display`, `numbered-list-card`, `dictionary-card`) render at any `--size` but are not laid out for a portrait slide: use them only when no carousel component fits, and look at the PNG.

Use sRGB, no stroke and no gradient on the type, a black or near-black ground (R-PKG-02 translated: #000000 to #120805).

## The slide system [C, each row cites the measured rule it translates]

| slide | job | layout | translated from |
|---|---|---|---|
| 1 cover | stop the swipe with a claim | black ground; guest face left mid-speech, host right reacting (if you use two faces); the claim in white heavy grotesque, centred, 4-8 words, 2-4 lines, the largest object; exactly ONE red square-cornered box behind one emotional word; your brand mark top-left | R-PKG-02 to R-PKG-07 |
| 2 to n-2 value | one idea per slide: a rule, a number, a quote or a step | see slide types below | R-CAP-14, R-CAP-22, R-CAP-42 |
| n-1 low point or contrast | the cost or the problem, in a restrained look: desaturate the photo, one red word | optional | R-LOOK-06 [A], R-TRL-37 |
| n closer | an unpaid promise: the strongest item is not on the slide; name where the answer lives | question or incomplete line, one line only | R-TRL-28, R-STO-13 |

Cover size: the thumbnail cap height is 14-21% of frame height (100-150 px on 720). On a 1350 px slide that is about 190-285 px cap height; on 1920 px about 270-400 px. Scale down if the claim needs 3-4 lines. The cover line is its own hook, not the episode title and not the trailer's first line (R-PKG-09). Choose the voice per episode: Title Case second person for a skill or warning, lowercase guest quote when the guest's line is the hook (R-PKG-08 [B]).

### Slide types

1. **Quote slide.** The other party's words in large white type at centre, curly quotation marks, italic serif or large sans, the speaker's photo defocused behind (R-CAP-42, R-GFX-24). Use only the speaker's real words; never change meaning (R-QA-09). Component: [`../components/carousel-quote-slide/`](../components/carousel-quote-slide/) (laid out for 4:5; the 16:9 [`quote-card`](../components/quote-card/) is the source look).
2. **Number slide.** One number, in a display face, larger than the text around it; glow green for money or a multiplier (R-CAP-22, R-CAP-27); a short label in lowercase connective words. Component: [`../components/carousel-quote-slide/`](../components/carousel-quote-slide/) with the number as a word in the `number` role (as in `04-number.props.json`); the 16:9 source look is [`number-display`](../components/number-display/).
3. **Stack slide.** A word-stack caption layout: 1-4 lines, 2-4 words per line, payload word 2-3x the connectives, white speaker text, one red word per slide at most (a stricter slide default; the measured limit is one or two red words per stack) (R-CAP-07, R-CAP-14, R-CAP-25, R-CAP-26). Component: [`../components/carousel-quote-slide/`](../components/carousel-quote-slide/) with `quoteMarks` false (or [`word-stack-caption`](../components/word-stack-caption/) on a still plate, checked by eye).
4. **Numbered-list slide.** By default no card per item; the "NO.3" card exists only where the numbered list itself is the content (R-GFX-19, R-GFX-20). Show two or three items and hide at least one: pixelate or blur the last (R-GFX-22, R-TRL-28). Component: [`../components/carousel-list-slide/`](../components/carousel-list-slide/) (the 4:5 stack of paper cards with the last one mosaicked); the sources are [`numbered-list-card`](../components/numbered-list-card/) and [`mosaic-redaction`](../components/mosaic-redaction/).
5. **Definition slide.** A concept defined: serif word, "noun phrase", two-line definition (R-CAP-44). No 4:5 component exists; use the 16:9 component rendered at 1080x1350 and check the PNG by eye: [`../components/dictionary-card/`](../components/dictionary-card/).
6. **Closer slide.** [`../components/carousel-cta-slide/`](../components/carousel-cta-slide/): the unfinished line, your handle and a note; no strongest item.
7. **Photo slide.** The guest's own photo in a soft frame with a vignette (R-BRL-09, R-BRL-07); never a bare still; add a one-line caption for what it shows.

### Colour meaning on slides [A rules, applied to stills]

White is the speaker; red for the one friction word, using one red shade (one colour token) for the whole carousel (R-CAP-25) and at most one or two red words per stack (R-CAP-26; one per slide is the stricter slide default); amber for the interviewer's own question (R-CAP-28); green with glow only for hope, a solution or money (R-CAP-27). Pick the restrained palette (white, red, amber) for a heavy topic and the broad palette for a light one (R-CAP-29 [C]). Do not rotate colours for variety.

## From a quote to a 6-slide carousel (worked example)

Placeholders only: a made-up guest ("DANA WHITFIELD") and a made-up quote; replace them with real words from your transcript (`words.json`; a quote is never reworded, R-QA-09). Every file below is in [`process/examples/carousel-quote-to-6/`](../process/examples/carousel-quote-to-6/). Run the commands from your clone with `$DOAC_PLAYBOOK` set as in the [install section](../README.md#quick-start) (or `cd` into the clone and drop the prefix); Chrome and ffmpeg are needed.

**1. Choose the story.** One claim, from the story sheet: the guest says "Everything you were taught about being tired is wrong." The carousel promise is that sentence; the thumbnail and trailer must make the same promise (R-PKG-01).

**2. Plan six slides** (a craft default, tier C):

| n | job | component | the words on it | measured rule translated |
|---|---|---|---|---|
| 1 | cover | `carousel-hook-slide` | "you never / learned how / to stop" (the red box sits behind "stop") | R-PKG-02 to R-PKG-07 |
| 2 | the quote | `carousel-quote-slide` | the guest's answer in curly quotes, credit line "DANA WHITFIELD" | R-CAP-42, R-GFX-24 |
| 3 | the claim sharpened | `carousel-quote-slide` | "you are NOT exhausted because you do too much" | R-CAP-14, R-CAP-26 |
| 4 | the number | `carousel-quote-slide` with a `number` role word | "4,000" in the display face, larger than its label | R-CAP-22 |
| 5 | the list, with one hidden | `carousel-list-slide` | two readable items and one mosaic | R-GFX-22, R-TRL-28 |
| 6 | the closer | `carousel-cta-slide` | "the sticky-note rule is in the FULL episode." plus your handle | R-TRL-28, R-STO-13 |

**3. Write one props file per slide.** The cover (`01-hook.props.json`):

```json
{"ground": "black", "voice": "quote", "capFrac": 0.085, "boxRed": "#FE0000", "brand": true, "brandText": "YOUR LOGO",
 "lines": [{"text": "you never"}, {"text": "learned how"}, {"text": "to stop", "boxWord": "stop"}],
 "swipe": {"index": 1, "total": 6}}
```

A quote slide (`02-quote.props.json`) is a flat word list; `role` says how each piece is drawn (`connective`, `payload`, `reflective`, `number`), `br` ends a line, and `swipe` carries the slide's place:

```json
{"ground": "black", "mode": "broad", "payloadScale": 2.5, "baseFrac": 0.046, "quoteMarks": true,
 "words": [{"text": "everything you", "role": "connective", "br": true}, {"text": "were taught", "role": "connective", "br": true},
           {"text": "about being", "role": "connective"}, {"text": "TIRED", "role": "payload", "br": true},
           {"text": "is", "role": "connective"}, {"text": "wrong", "role": "reflective"}],
 "source": "DANA WHITFIELD", "swipe": {"index": 2, "total": 6}}
```

The list slide (`05-list.props.json`) has `items` (`{"text": ..., "hidden": true}` on the withheld one), a `title` word list whose number counts every card, hidden ones included, a `blockFrac` of at least 0.25 and an optional `teaser`. The closer (`06-cta.props.json`) has `words`, `handle`, `note`. The full props are in each component's `props.schema.json`; start from its `sample.props.json`.

**4. Render each slide at 1080x1350** (headless Chrome, one PNG per call):

```bash
cd "$DOAC_PLAYBOOK"; D=process/examples/carousel-quote-to-6; mkdir -p out
python3 components/_lib/render.py carousel-hook-slide  --props $D/01-hook.props.json  --size 1080x1350 --out out/slide-01.png
python3 components/_lib/render.py carousel-quote-slide --props $D/02-quote.props.json --size 1080x1350 --out out/slide-02.png
python3 components/_lib/render.py carousel-quote-slide --props $D/03-quote.props.json --size 1080x1350 --out out/slide-03.png
python3 components/_lib/render.py carousel-quote-slide --props $D/04-number.props.json --size 1080x1350 --out out/slide-04.png
python3 components/_lib/render.py carousel-list-slide  --props $D/05-list.props.json  --size 1080x1350 --out out/slide-05.png
python3 components/_lib/render.py carousel-cta-slide   --props $D/06-cta.props.json   --size 1080x1350 --out out/slide-06.png
```

`process/examples/carousel-quote-to-6/contact-sheet.png` is the six slides side by side (made from these renders).

**5. Check the set.** Put the six slides in an `overlays.json` plan: `"frame": [1080, 1350]` (that is what tells the component checks the slide is 4:5), `"format": "9:16"` (the nearest allowed value; the checker has no `4:5` format), one `"card"` shot and one overlay per slide, each with `component` and the same `props` as its file. The example plan is `process/examples/carousel-quote-to-6/overlays.json`. Then:

```bash
python3 qa/check_design.py process/examples/carousel-quote-to-6/overlays.json --strict    # 6 overlays, 0 FAIL, 0 WARN
```

The checks per slide are in each component README (margins, line and word counts, a hidden list item that is last, one red word, straight quotes, a digit outside the `number` role, swipe index and total). Fix every FAIL; read every WARN. It does not read the picture, so open `out/slide-0N.png` and check the cover, the text-over-face rule and the closer by eye.

**6. Hand over.** Export the PNGs (or JPGs) at 1080 px wide in sRGB, no audio, and write `variants/carousel-01.json` ([schema](../process/schemas/variants.json), `product: "carousel"`, `tier: "C"`, `adaptation: true`, `slides[]` with `n`, `role`, `text`, `component`, `props_file`, `source_words`; it validates with `python3 process/validate.py <project>`). State in the note that the set is an adaptation.

**One red shade per carousel** (the same meaning as one red shade per episode, R-CAP-25: one colour token, not one red word). The cover's box uses the thumbnail red (`boxRed` `#FE0000`, R-PKG-05). The stack slides use the caption red (`friction_red`, `#F2384B` in `design/tokens.json`) for a friction word. In the example no slide uses a friction word, so the set has the one red; if you add one, keep the same single red token everywhere and use no more than one red word per slide (R-CAP-25 for the single shade; R-CAP-26 allows one or two per stack, one per slide is the stricter slide default). The two red hexes are two token values for two different measured jobs (a thumbnail box and a caption word); if that reads as two reds on your set, set `boxRed` to your caption red.

## Steps

1. Pick the carousel's single promise from the story sheet. One carousel, one claim (thumbnail and trailer promise must match, R-PKG-01).
2. Choose 3-8 body-slide contents from the harvest: the moment of value, a quotable line, one number, the low point and one open question. Cut anything you cannot justify in one line (R-QA-02).
3. Write each slide's text from the guest's own words, 4-8 words on the cover, at most 2 lines on a stack, one number per number slide. Asterisk swear words (R-CAP-41).
4. Place text on the empty side of the face; never over eyes, mouth or face (R-CAP-08). Keep inside the safe zones above.
5. Build slides from the components, one PNG each, as in the worked example above (`python3 components/_lib/render.py carousel-quote-slide --props my.json --size 1080x1350 --out out/slide-03.png`; each component README lists its props; needs Chrome). Check the set with `python3 qa/check_design.py overlays.json --strict`: for 1080x1350 set `"frame": [1080, 1350]` and `"format": "9:16"`; for 1080x1920 set `"frame": [1080, 1920]` and `"format": "9:16"`.
6. Export PNG or JPG at 1080 px wide, sRGB; keep a master with layers. No audio.
7. Review the set as a swipe, slide by slide: does each slide earn the next swipe, does the closer leave the strongest item out, does every element pass the one-line justification test?

## Checks

- [ ] Cover follows R-PKG-02 to R-PKG-07 translated: dark ground, 4-8 words, one red box, no outline or glow on the claim, brand mark small.
- [ ] One red shade per carousel (not one red word; see "One red per carousel" above), at most one or two red words per stack; green only for hope or money; amber only for the interviewer.
- [ ] Every number is in a display face and larger than its label; every quote has curly quotes and a real speaker.
- [ ] No bare photo; no text over a face; inside safe zones.
- [ ] The last slide does not give the strongest item.
- [ ] No outside-tutorial style (highlighter swipe, comic cutout) used as if it were DOAC's.

## Common mistakes

- Treating this adaptation as DOAC fact; writing "DOAC carousels use ..." anywhere.
- Using the episode title as the cover line (R-PKG-09).
- Rotating colours for variety; two red shades; green for decoration (R-CAP-25 to R-CAP-27).
- Showing all list items and giving the answer on the last slide (R-TRL-28, R-QA-14).
- Using a real DOAC logo, host photo or episode still without rights.

## Evidence limits

No DOAC carousel exists in any source: slide count, aspect, margins, sizes and the closer are craft defaults (tier C). The translated colour, type and quote rules are measured on video trailers, not stills.
