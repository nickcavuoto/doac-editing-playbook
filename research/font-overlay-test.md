# Font overlay test on DOAC caption stills (2026-12-04)

Question: can the caption typefaces be identified from the measured openings? Short answer: the class yes, the family no.

## Method
- Frames pulled at known caption times from the 720p opening files (the only resolution held: 1280x720, H.264). Words cropped by threshold, scored as the overlap (IoU) of the word or glyph mask against the same text rendered in candidate fonts, best weight per font, with a penalty for aspect-ratio mismatch.
- Candidates: Helvetica Neue (Regular to Thin, Medium, Bold), Helvetica, Arial, SF (system), and the open families Inter, Montserrat, Archivo, DM Sans, Figtree; for display faces Playfair Display, Bodoni Moda, Abril Fatface, DM Serif Display, Chonburi, Prata, Libre Baskerville, Libre Caslon Display, Times Bold.
- Three frames in the body-caption class, one fat-face card, one serif keyword. Scores are a ranking aid, not proof: compression, glow, tracking and scale all move them.

## Results
| Frame | Words | Best scores | Reading |
|---|---|---|---|
| Hart 4.5 s card | THAT'S (thin), HOLDING (bold), YOU (light) | thin and light words: Inter, DM Sans, Figtree, Helvetica Neue Regular within 0.02; bold: Archivo 0.80, Montserrat 0.78, Inter 0.76, Helvetica Neue Bold 0.74 | Neo-grotesque with a thin-to-black range; the bold word is set wider than any candidate renders at default tracking, so tracking or a stretched scale is in play. The G in HOLDING has a spur, which fits Helvetica Neue better than Inter, by eye only. |
| Tomlinson 2.5 s, lowercase lines | three lines, medium to bold | Helvetica Neue Medium 0.68-0.73, Inter 0.67-0.77, SF 0.67-0.78, Archivo 0.67-0.70 | Inter, SF and Helvetica Neue are indistinguishable at this resolution (spread under 0.03). |
| Pearlman 38.5 s | LIFE (serif keyword) | Playfair Display Black 0.62, Bodoni Moda Black 0.62, Abril Fatface 0.57, Times Bold 0.56 | High-contrast bold serif; no close match. |
| McConaughey 72.5 s | 14.5, MILLION (green glow) | MILLION: Playfair Black 0.45; 14.5: DM Serif Display 0.53 | Fat-face Didone class; every candidate scores low, so the family is not among those tested. Glow and the wide set of MILLION also distort the mask. |

## What this changes
- R-CAP-16 (class) is unchanged and now has a second kind of support. R-CAP-17 stays at tier C: Inter remains a sound open stand-in; Helvetica Neue is as likely for the thin-to-bold cards.
- Not resolved: the real family. Needs either 1080p or higher stills of a clean word (the Hart card is the best candidate) run through Adobe Fonts Visual Search or a similar identifier, or the insider.
- Do not state any family as DOAC's confirmed font.
