---
title: "Playbook: B-roll, stills and archive"
summary: "Plan, source, treat and place B-roll for a trailer or episode: every shot pictures a spoken word, non-interview material stays at 25-50% of the trailer in two to four blocks, sources are chosen guest-first and stock-last, and no still or stock shot is ever dropped in raw."
status: "working draft, unofficial independent study"
evidence tier mix: "Motivation, share, duration by job, source order, proof pictures, still framing and archive treatment are A (measured on several openings, consistent with the insider). Composite shots, own-footage proof, beat grading of stock and the body's photo-card rules are B (one opening or one episode). AI footage guidance is B (one insider, no clip verified). Source logging and the pick-up list are C."
---

# Playbook: B-roll, stills and archive

> Unofficial independent study. "B-roll" here means any non-interview picture: archive, stills, screen captures, stock, filmed props, AI footage and composites. Numbers come from eight measured trailer openings and one measured episode; the one insider describes intent, not settings.

**What you will make.** A `broll-plan.json` (schema [`../process/schemas/broll-plan.json`](../process/schemas/broll-plan.json), example [`../process/examples/broll-plan.json`](../process/examples/broll-plan.json)): one row per B-roll shot with the spoken word it pictures, its source, its duration, its treatment and its rights note, plus a pick-up list of what must be shot or requested. Full chapter: [09 B-roll, stills and archive](../docs/09-broll-stills-archive.md). Rules: [`../reference/cutting-and-broll.md`](../reference/cutting-and-broll.md). Skill: [doac-broll-archive](../skills/doac-broll-archive/SKILL.md). Agent: [broll-researcher](../agents/broll-researcher.md).

## Inputs

The locked dialogue foundation (B-roll is its own pass, after music; see [production-process](production-process.md)), the transcript with word times, the guest research sheet (family, school, career, props, mementos), the guest's own material, and a source log.

## Step 1. Find the words that need a picture [A]

1. Mark every concrete noun, place, number, name and metaphor in the locked lines. Leave an aphorism or a confession on the guest's face (R-BRL-02).
2. For each mark write the word it pictures. If you cannot name the word, the shot does not exist (R-BRL-01).
3. When a person, brand or event is named, show that thing within the same second, using real footage of it (R-BRL-05).
4. Budget the share: non-interview material is 25-50% of the trailer, gathered in two to four blocks, not sprinkled (R-BRL-03). The body of the episode is different: photo inserts only (step 6).

## Step 2. Size each shot by its job [A] (R-BRL-04)

| job | duration |
|---|---|
| flash montage, one clip | 0.04-0.5 s |
| credential or ident proof | 0.9-1.5 s |
| story illustration | 1.8-4 s |
| evidence still | 1-3.7 s |
| satellite or archive run | up to 7.2 s |

## Step 3. Source in this order [A] (R-BRL-07)

1. The guest's own material: family and childhood photos, their footage and posts, clips from their own show or tour.
2. Broadcast and TV archive.
3. Footage you film for the episode: a prop on the set, objects on the table, a new interview with a third person; a promise clip may run silent [B] (R-BRL-17).
4. Stock last.

Prove credibility with real-world clips, one clip per claim: TV appearances, stage and concert footage, readers holding the book, locker-room or set clips (R-BRL-08). Borrowing the guest's own show or channel footage is a credibility shot [B] (R-BRL-18). Where music rights are limited, build your own B-roll and a style and let the guest or label approve the elements [B] (R-BRL-19). Log every source, licence and clearance in the plan; no source says how DOAC clears TV archive, stage footage or a guest's posts (see the gaps in [09](../docs/09-broll-stills-archive.md)).

## Step 4. Prove each fact with its own picture [A] (R-BRL-06)

| claim | picture |
|---|---|
| a place | a stamp or an aerial (component [`location-stamp`](../components/location-stamp/)) |
| a number | the thing counted |
| a time | a clock |
| a route | a sign |
| a claim | a screen capture |
| family | their photos |

## Step 5. Treat every shot; nothing goes in raw [A]

- Never show a still bare: put it in a frame (white print border, lit frame, polaroid, film strip or soft-edged window), add a vignette and a slow push of a few percent, and blur-resolve it in (R-BRL-09; the three-step still build is [Cutting Recipe 6](recipes.md)).
- Archive video: full frame for success, in a window for old or degraded footage (R-BRL-10).
- When proof sits beside or over the guest, keep the guest or the plate defocused behind it so the proof is the sharp thing (R-BRL-11).
- Drain colour to black and white or desaturate for a negative, reflective or tragic beat; bring colour back on the hopeful line (R-BRL-12). Grade stock to the beat: red tint or red splat for pressure, cold teal for fragility, B&W with a chromatic offset for betrayal [B] (R-BRL-13).
- Never drop stock in raw or generic. Justify each shot and add at least one treatment: grade, overlay, composite, window or caption (R-BRL-14, R-QA-15).
- For the one line that most needs a picture, composite instead of cutting: layer the guest, the prop and the effect in one frame [B] (R-BRL-15).
- To show a career or a time span run archive from degraded to sharp: VHS and glitch first, stills and clean stand-up next, then a wall of clips resolving into a sharp arena wide (R-BRL-16).
- Pair every treated shot with the caption rules in [captions-and-typography](captions-and-typography.md): B-roll under a voice-over gets that voice-over's words, one clip per clause; pure B-roll without VO gets no caption (R-CAP-43, R-CAP-05).

## Step 6. The episode body: photo cards only [B] (R-BRL-24)

In a full episode use photo inserts only: about 19 or more across 126 minutes, 3.5-17 s each (median about 6.5 s), most in the first 70 minutes, as a rounded card drifting on black. No stock, no film clips and no screen graphics except in the sponsor read (R-EPI-11). Collect the family, school and film photos and a handwritten card at ingest (R-ING-08, tier C). See [episode-16x9](episode-16x9.md).

## Step 7. AI footage, with limits [B] (single insider, no clip verified)

- Use AI footage for story scenes the budget cannot film, keep each to about 10 s and add animation or camera motion so it feels settled (R-BRL-20).
- Use AI to lift craft, never to replace the story: enhance stock, build a gag or a hit moment, free hours for another piece (R-BRL-21, R-QA-17).
- For an AI costume or character gag on the host: cut on the beats, one variant per beat, and match the real footage to the AI shots by lowering the light and adding a slight blue cast to the real shot (R-BRL-22).
- Write the exact lines of a guest intro card yourself (R-BRL-23). Do not use one AI voice; stitch several (R-QA-15). Label AI shots in the log; no measured opening is identified as AI footage.

## Step 8. Review with the sound off [B]

Watch the B-roll pass with the sound off: every shot must read as the word it pictures. Then run the one-line justification test (R-QA-02) and the face rule: B-roll never covers a line that needs the guest's face.

## Checks

- [ ] Every shot has a named spoken word (R-BRL-01).
- [ ] Share 25-50% in two to four blocks (R-BRL-03).
- [ ] Each shot is sized by its job (R-BRL-04).
- [ ] Source order guest, archive, filmed, stock; every source logged with a licence note.
- [ ] No bare still, no raw stock (R-BRL-09, R-BRL-14).
- [ ] Proof is sharp and the guest defocused when side by side (R-BRL-11).
- [ ] The body uses photo cards only (R-BRL-24).

## Common mistakes

- Illustrating an aphorism or a confession instead of holding the face.
- Spreading B-roll evenly instead of in blocks.
- Treating a still as a cut: no frame, no vignette, no push.
- Stock shots next to each other without distinct treatments.
- Quoting the body's photo-card rule for the trailer, or the trailer's montage speeds for the body.

## Evidence limits

B-roll shares come from eight openings. The body rule rests on one 126-minute episode. How DOAC clears and removes watermarks from third-party material is unknown, so clear and clean your own. AI footage guidance comes from one insider.

Related: [trailer-16x9](trailer-16x9.md), [colour-grading](colour-grading.md), [graphics-and-components](graphics-and-components.md).
