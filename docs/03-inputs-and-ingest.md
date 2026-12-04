---
title: "03. Inputs and ingest"
summary: "Get footage, transcript and reference material into a project you can cut fast, with the right frame rate, a labelled set of coverage positions and a separate selects sequence."
status: "working draft, unofficial independent study"
evidence: "Thin. Frame rate and resolution are measured on delivered files (A, mechanism unknown); everything else is a craft default (C) and is marked so."
---

# 03. Inputs and ingest

**Goal** Get footage, transcript and reference material into a project you can cut fast, with the right frame rate and enough coverage.

**Time budget** Not stated.

**Evidence** Thin. Frame rate and resolution are measured on the delivered files (A, with the mechanism unknown); everything else is a craft default (C) and is marked so. No source states cameras, sync, proxies, codec, bitrate, colour space or folder naming.

Previous: [02 Roles, workflow, turnaround, review chain](02-roles-workflow.md). Next: [04 Pre-edit story work](04-pre-edit-story-work.md).

## Inputs

- Recording files (all cameras, all audio), if you have them.
- The guest research sheet (R-ROL-09).
- Transcript of the whole episode (R-ING-05).
- Archive material the guest or team supplies (photos, film clips, documents).

## Steps

1. Set the sequence frame rate to the source rate. Delivered files are 25 fps for UK-origin episodes (Greene, Adesanya, Grover, McConaughey, Tomlinson, Pearlman, Hart and both Clips files) and 24 fps for the interpreted Zelenskyy episode [A] (R-ING-01). This is the rate on the YouTube copy; the camera and project rate are unknown, so the mechanism is [C]. Shorts are 24 and 30 fps (R-CLP-12, R-CLP-18). If you are not matching an existing DOAC delivery, choose the rate that suits your own footage and platform: 24, 25 or 30 pass.
2. Plan a UHD 3840x2160 master for current episodes: 2024-26 uploads are offered at 2160p (VP9); the two 2022 uploads top out at 1080p [A] (R-ING-02). Resolution of the master is deduced from what YouTube lists.
3. Label at least ten coverage positions in a studio episode [B] (R-ING-03, R-CUT-08):
   1. guest 3/4 medium with mug (home shot),
   2. guest tight,
   3. guest left profile,
   4. host front medium,
   5. host tight or profile,
   6. host arms-crossed listening,
   7. wide two-shot of the set,
   8. over-the-shoulder,
   9. reverse over-the-shoulder,
   10. prop or hands shot.

   Whether the tight shots are separate cameras or punch-ins on one camera cannot be told from stills [C].
4. Ingest the host's listening and reaction coverage as a first-class angle [A] (R-ING-04). Hosts appear in 3-18 shots of a trailer (R-CUT-09) and about 16% of body screen time (R-CUT-33).
5. Get the whole transcript and read it before cutting [B] (R-ING-05, R-STO-01). When travelling, export it as a script and read it on a tablet. OUTSIDE REBUILD, not DOAC's tool: in Premiere, Text panel, Transcript tab, three-dot menu, Export, "Export to text file" (one tutorial, mkpt).
6. Build trailer selects in a second sequence and leave the original timeline untouched [B] (R-ING-06). Colour-code markers as you watch. OUTSIDE REBUILD variants [C]: duplicate and stack timelines with green = use, orange = maybe, red = questions (OZv9); a separate "Soundbites" sequence of 3-10 s clips (4tpm); colour labels (mkpt). The 3-10 s length does not describe DOAC trailers (R-TRL-33).
7. Use a de-fluffed pod cut (about 1 hour from about 2) only as a trailer selects tool, never as the long-form edit [B] (R-ING-07). The long-form keeps the guest's pauses (R-CUT-34).
8. Do not remove every silence at ingest [A] (R-ING-10). The first step of removing every silence is an outside podcast rule, and the DOAC body has about 11% of its time in pauses of 1 s or more (median 1.4 s).
9. Collect archive photos and documents for the body at ingest, from the research brief and the guest's own material [C] (R-ING-08). The measured body shows about 19 captioned family, school and film photos and a handwritten card. Who sources them is not stated.
10. Plan pick-ups for the host solo message and for sponsor reads [C] (R-ING-09). The host solo message is graded about 30% darker than the interview host (mean luma 48-51 vs 67-69), and one sponsor read sits in a dimmer, different set. That they are separate sessions is our inference.
11. Craft defaults for what no source covers (tier C, not DOAC evidence): one folder per camera and per audio source; keep originals read-only; ingest to a single shared name pattern; sync multicam by timecode or waveform before any cutting; make proxies if the 2160p files will not play in real time; do not apply noise reduction at ingest. Use your house standard for all of these.

## Decision points

| situation | do | rule |
|---|---|---|
| UK-origin recording | 25 fps sequence | R-ING-01 [A] |
| Interpreted or translated interview (Zelenskyy) | 24 fps sequence | R-ING-01 [A] |
| Current episode | 3840x2160 master | R-ING-02 [A] |
| Legacy 2022 match | 1080p master | R-ING-02 [A] |
| Tight shots look like punch-ins | Treat as a framing choice; check the plate resolution before cropping | [C] craft default; background R-ING-03 [B] |
| Time is short | Read the transcript anyway; cut the testing, not the reading | R-ROL-04 |

## Checks before you move on

- [ ] Sequence frame rate matches the source.
- [ ] Every coverage position is labelled or you know which are missing.
- [ ] Transcript exported and read in full.
- [ ] Selects live in a second sequence; the original timeline is untouched.
- [ ] No blanket silence removal on the body.
- [ ] Archive photos and film clips from the guest are collected ([09](09-broll-stills-archive.md) and [12](12-full-episode.md) use them).

## Common mistakes

- Running a "remove all silences" pass over the whole recording (R-ING-10).
- Using the de-fluffed pod cut as the long-form edit (R-ING-07).
- Treating the outside "3-10 s soundbite" selects sequence as DOAC practice.
- Treating the host's solo message and sponsor reads as ordinary interview footage: they have their own grade and set (R-ING-09).
- Trusting contact-sheet tile timestamps. In the measured set a tile on the 30 s full-episode sheets was the label plus 15 s (plus 2.5 s on 5 s sheets). Pull frames at the stated time.

## Reference frames

Look these up on YouTube by video id and time. No images ship with this playbook.

| source | time | what it shows | rules |
|---|---|---|---|
| McConaughey full episode, video id QMzxNfX-uAg | 161 s | Wide two-shot of the studio set: guest left, host right, round table, chandelier, slatted wall. Coverage position 7. | R-EPI-01, R-EPI-09 |
| McConaughey full episode, video id QMzxNfX-uAg | 1545 s | Over-the-shoulder: the host's back in the foreground, the guest speaking beyond. Coverage position 8. | R-EPI-09 |
| McConaughey full episode, video id QMzxNfX-uAg | 143 s (in the host solo message) | Host tight shot with a dark, warm grade, hand raised, shelf out of focus behind. Compare with the next frame. | R-EPI-02, R-ING-09 |
| McConaughey full episode, video id QMzxNfX-uAg | 4150 s (in a sponsor read) | Host facing camera against a bookshelf. This set is dimmer than the interview set (compare the standard host look at 164 s). | R-ING-09, R-EPI-14 |

## Gaps

- Cameras, number of cameras, sync, proxies, folder and naming conventions, project frame rate and colour space are not stated by any source. Use your house standard (C).
- Whether tight shots are separate cameras is undecidable from stills.
- Where the archive material comes from is not stated; the research brief is the likely route (C).
