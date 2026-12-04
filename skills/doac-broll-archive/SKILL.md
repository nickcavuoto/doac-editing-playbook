---
name: doac-broll-archive
description: "B-roll, stills and archive planning for a DOAC-style edit. Use when the user says: add B-roll, what footage should cover this, find archive, how to show photos, stock footage, AI footage, picture this word, B-roll plan, treat the archive, framed photos, source order, how much B-roll. Gates every shot to a spoken word, budgets 25-50% in two to four blocks, orders sources guest-first, treats stills and stock, and bounds AI footage."
title: "Skill: doac-broll-archive (motivated B-roll, source order, treatment)"
summary: "Plan the non-interview material: every shot pictures a spoken word, 25-50% of a trailer in two to four blocks, guest's own material first and stock last, no bare stills, no raw stock, shot lengths by job, and AI footage kept short and animated."
status: "working draft, unofficial independent study"
evidence tier mix: "Motivated B-roll, source order, shot sizes and treatment are A (eight openings, outside consistent). Episode-body photo cards are B (one episode). Every AI rule is the insider only (B); no frame of AI footage was identified. Rights handling and recipes are craft defaults or outside rebuilds (C)."
---

# doac-broll-archive

Unofficial independent study. Distils chapter [09 B-roll, stills and archive](../../docs/09-broll-stills-archive.md). Agent role: broll-researcher (`broll-plan.json`, pick-up list; stage 5). Related: [doac-colour-look](../doac-colour-look/SKILL.md) for treatment colour, [doac-graphics-components](../doac-graphics-components/SKILL.md) for frames and cards, [doac-episode-body](../doac-episode-body/SKILL.md) for the photo cards. Playbook: [broll-and-archive](../../playbooks/broll-and-archive.md).

## Inputs

`cut-plan.json` with the places where a spoken word has no picture, `research.md`, the guest's own photos and clips, a source log (file, rights holder, licence, date), `brief.json` AI policy (default: no AI footage, no AI voice).

## Steps

1. **Gate every shot [A]** (R-BRL-01): tie each B-roll shot to a spoken word or fact; if you cannot say which word it pictures, delete it. Decorative exceptions about one beat per trailer. B-roll goes on concrete nouns and metaphors; an aphorism or a confession stays on the guest's face (R-BRL-02).
2. **Budget the amount [A]** (R-BRL-03): non-interview material 25-50% of the trailer, in two to four blocks (by shots: Hart 39%, Greene 40%, McConaughey 25%, Zelenskyy about 50%). Episode body: photo inserts only, at least 19 across 126 min, 3.5-17 s each (R-BRL-24 [B], one episode).
3. **Pick the source in this order [A]** (R-BRL-07, R-BRL-08): the guest's own material first (family and childhood photos, their footage, posts, clips from their show); then TV and broadcast archive, stage, concert and set clips; stock last. Footage you filmed for the episode (a prop, objects on the table, a new interview with a third person) counts as proof; a promise clip may run silent [B] (R-BRL-17). Borrowing the guest's own show footage is a credibility shot [B] (R-BRL-18).
4. **Name it, show it [A]** (R-BRL-05): when a person, brand or event is named, show real footage of it within the same second. One clip per claim for credibility (R-BRL-08).
5. **Prove a fact with its own picture [A]** (R-BRL-06): a place with a stamp or aerial, a number with the thing counted, a time with a clock, a route with a sign, a claim with a screen capture, a family with their photos.
6. **Size the shot by job [A]** (R-BRL-04): flash montage 0.04-0.5 s per clip; credential or ident proof 0.9-1.5 s; story illustration 1.8-4 s; evidence still 1-3.7 s; a satellite or archive run up to 7.2 s.
7. **Never show a still bare [A]** (R-BRL-09): put it in a frame (white print border, lit frame, polaroid, film strip or soft-edged window), add a vignette and a slow push of a few percent, blur-resolve it in. Percentages are analyst notes, not measurements.
8. **Treat archive [A]:** full frame for success; a window for old or degraded footage (R-BRL-10); to show a time span run degraded to sharp (R-BRL-16); keep the guest or plate defocused when proof sits beside it so the evidence is sharp (R-BRL-11).
9. **Treat stock [A/B]:** never raw or generic; justify each shot and add at least one treatment (grade, overlay, composite, window or caption) (R-BRL-14); B&W or desaturate for negative beats, colour back on the hopeful line (R-BRL-12); a starting grade by beat: red for pressure, cold teal for fragility (R-BRL-13 [B]); for the line that most needs a picture, composite guest, prop and effect in one frame (R-BRL-15 [B]).
10. **AI footage (insider only, B; the director must opt in)** (R-BRL-20 to R-BRL-23): for story scenes the budget cannot film, keep it to about 10 s and add animation or camera motion; use AI to lift craft, not to replace the story; grade the real footage toward the AI plate (lower the light, a slight blue cast) (R-LOOK-16, R-LOOK-17); an AI voice for a guest-intro card means exact lines you wrote, several voices stitched (R-BRL-23, R-SND-26). Never give an AI the transcript to write the trailer or pick the hook (R-TOOL-04). Check first whether worked archive or stock would do (R-BRL-14).
11. **Sound-off pass [B]** (R-CUT-30): watch the B-roll with sound off; does each shot hit, is the run too fast or too slow?
12. **Clear your material [C]:** keep the source log; remove broadcast bugs and watermarks you are not cleared to show.

## B-roll by kind of claim (decision table) [A]

| claim in the line | show | treatment |
|---|---|---|
| a person, brand or event named | real footage or photo within the same second | full frame or framed; name card on first mention |
| a place or date | aerial or establishing shot | location stamp |
| a number | the thing counted, or a glow numeral | hold 1-2 s |
| a document or claim | screen capture, one phrase sharp, rest blurred | slow zoom |
| family or upbringing | the guest's own photos | framed, vignette, slow push, blur-resolve |
| fame or success | stage, TV, concert archive | flash montage or full frame |
| old time or struggle | degraded archive in a window, B&W | rewind or glitch in, sharper over time |
| loss or low point | B&W or desaturated archive | colour returns on the hopeful line |
| an abstract idea | stock, worked on, or a composite | grade, overlay, caption |
| an aphorism or confession | nothing; stay on the face | tight guest shot, slow cutting |

## Outputs

`broll-plan.json` ([schema](../../process/schemas/broll-plan.json)), a pick-up list of what must be shot or sourced, a source log. Components used: [`../../components/location-stamp/`](../../components/location-stamp/), [`../../components/mosaic-redaction/`](../../components/mosaic-redaction/).

## QA gates

Every shot names its spoken word; non-interview share 25-50% in two to four blocks; sources in order; no bare still; no raw stock; AI shots opted in, under about 10 s, animated; rights logged; sound-off pass done. Coverage rows decided.

## Common mistakes

- Decorative B-roll; stock dropped in raw (R-BRL-01, R-BRL-14).
- B-roll over an aphorism or confession (R-BRL-02).
- Static, mismatched AI footage beside real footage (R-LOOK-16, R-LOOK-17).
- Copying a bug or watermark from an archive source.

## Evidence limits

No source describes how DOAC clears rights. The AI rules are one witness and no measured frame is identified as AI. Photo-card push and vignette amounts are not measured.
