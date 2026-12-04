---
name: doac-export-delivery
description: "Export and deliver a DOAC-style package. Use when the user says: export the trailer, what settings, render for YouTube, frame rate, master size, loudness target, true peak, upload checklist, private link, monetisation check, dubbed audio, subtitle file, archive the project, delivery folder, platform versions. Covers frame rate matching the source, UHD master, loudness by product, the 9:16 version, private-link check, release slot and craft-default codec choices."
title: "Skill: doac-export-delivery (frame rate, size, loudness, release steps, archive)"
summary: "Hand over files whose frame rate, size and loudness match what DOAC's delivered copies measure, run the documented release steps (private-link check, release package, Monday or Thursday slot) and apply clearly labelled craft defaults for codec, bitrate, colour space and archive."
status: "working draft, unofficial independent study"
evidence tier mix: "Frame rate, size and loudness on platform copies are A or B as marked per step. Codec, bitrate, export preset, colour space, limiter and archive are craft defaults (C); no source states them. All numbers come from YouTube-delivered copies, not DOAC masters."
---

# doac-export-delivery

Unofficial independent study. Thin evidence: every measured value is from a platform copy. Distils chapter [15 Export and delivery](../../docs/15-export-delivery.md). Agent roles: orchestrator and the editor of record (stage 15), leak-and-licence-auditor before G5. Previous: [doac-qa](../doac-qa/SKILL.md). Packaging items: [doac-packaging](../doac-packaging/SKILL.md). Loudness design: [doac-sound-design](../doac-sound-design/SKILL.md). Playbook: [export-and-delivery](../../playbooks/export-and-delivery.md).

## Inputs

The finished picture and mix (episode, trailer, clip or short), the packaging, dubbed tracks if any, `qa-report.json` with verdict go or conditional (gate G4 passed).

## What DOAC's delivered files measure

| item | value | tier and rule |
|---|---|---|
| frame rate | sequence rate equals source rate: 25 fps for UK-origin, 24 fps for an interpreted episode; 24, 25 and 30 pass the QA script | A (R-ING-01) |
| master size | plan 3840x2160 for current episodes; 2022 uploads top out at 1080p; 2022 clips 1280x720 | A (R-ING-02, R-DEL-01) |
| episode file | one 16:9 file, end card baked in, body full-frame no letterbox | A (R-DEL-01, R-EPI-16, R-EPI-17) |
| episode loudness | about -16 to -17 LUFS, true peak at or below about -1 dBTP; whole episode -16.5 LUFS, LRA 9.4 | B (R-DEL-02, R-EPI-19) |
| host message and reads | about 3 LU hotter (-13.4 to -13.7 LUFS); trailer about 1 LU hotter than interview | B (R-SND-40) |
| 2025-26 opening | about -15 LUFS (-14.8 to -15.9 on the 150 s file with the host message; -15.1 to -16.0 on the trailer picture alone), LRA 4-8, true peak at or below about -0.5 dBTP | A (R-SND-37, R-SND-38) |
| closing shot and end card | about -20.7 LUFS | B (R-EPI-19) |
| clip | speech-only -17 to -19 LUFS, end card 4-5 dB louder | A (R-SND-41) |
| short | 9:16 (608x1080 in the measured copy), -17.5 and -15.0 LUFS, own end treatment | B (R-DEL-07, R-SND-41) |
| subtitles | upload no subtitle file; rely on auto captions; burn captions into trailers and shorts only | B (R-DEL-04, R-EPI-10) |
| dubs | publish dubbed audio when it exists and tell viewers how to switch | B (R-DEL-03, R-EPI-03) |

One outlier opening is -23.5 LUFS on the 150 s file (-24.9 on the trailer window) and the 2024 one -17.0; do not use them as the target.

## Steps

1. Confirm G4 passed and `brief.json` fps and master. Set the sequence to the source frame rate; never convert.
2. Export from the UHD sequence at the sequence rate with no scaling or frame-rate conversion [C] (craft default; R-DEL-01 [A] covers only the single 16:9 file).
3. Deliver the episode as one 16:9 file with the end card baked in. Trim a trailer file for the QA script to picture end plus the last black, no host message.
4. Master loudness per the table. Use a true-peak limiter ceiling about -1 dBTP, which leaves headroom for the lossy encode [C] (R-SND-39; an outside rebuild uses -0.1 dB, hotter than any measured DOAC file). Measure the export: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` and compare integrated LUFS, LRA and true peak. YouTube does not turn up quiet files.
5. Cut the 9:16 version as its own edit with its own end treatment, never the episode end card [B] (R-DEL-07); a 9:16 vertical from the same edit is a production choice, not a DOAC measurement (R-DEL-08 [C]). See [doac-shorts-9x16](../doac-shorts-9x16/SKILL.md).
6. Attach dubbed tracks if any, with the notice in the first question (R-DEL-03, R-EPI-03).
7. Upload to a private link and check whether the platform flags monetisation; swear words are asterisked in captions of any trailer or short [B] (R-DEL-06, R-QA-19, R-CAP-41).
8. Ship the release package together: thumbnail, title, description with chapters, tags, end screen, release slot Monday or Thursday about 08:00 UK [A] (R-DEL-05, R-PKG-28).
9. Run `python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json` on the trailer export before upload (use `--mode legacy` only for a deliberate 2022 look; a 2024-look trailer of about 90 s fails only the length check, which is expected, [the three looks](../../docs/01-format-overview.md#the-three-looks); `--thr 0.06` only for a one-camera edit, default 0.30 for multi-camera).
10. Run the leak-and-licence audit on the deliverables (G5): music and footage licences logged, no real DOAC logo, host artwork or episode still used without rights, no private paths in metadata.
11. Archive: keep a lossless archive of the locked timeline and graphics project files; folder structure, naming and proxies are not documented by any source [C].

## Craft defaults (tier C, not DOAC evidence; replace with your house standards)

- A high-quality H.264 or HEVC export in a 2160p preset, or a mezzanine such as ProRes if the platform's transcode follows. Look up the platform's current recommended upload bitrate for your frame rate and size; the values change and no source here gives them.
- Audio 48 kHz stereo, AAC for the upload file.
- Rec.709 SDR unless you know otherwise; DOAC's colour space is unknown.

## Decision points

| situation | do | rule |
|---|---|---|
| UK-shot episode | 25 fps | R-ING-01 |
| interpreted or overseas-shot episode | 24 fps | R-ING-01 |
| 2022-style episode | 1080p ceiling, bumper and title card | R-ING-02, R-FMT-02 |
| episode with dubs | notice in the first question, publish the tracks | R-DEL-03 |
| vertical short | 9:16, own end overlay or bug | R-DEL-07, R-CLP-12, R-CLP-18 |

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/qa/doac_qa.py" trailer.mp4 --mode current --thr 0.06 --out report.json
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir export.mp4 0.06
```

## Outputs

The release folder: master file(s), 9:16 file(s), thumbnail, `packaging.md`, `qa-report.json`, `RUN-LEDGER.md`, a lessons-learned note; gate G5 recorded by the director.

## QA gates

Frame rate equals source; loudness within the table for the product; true peak at the ceiling; private-link check recorded; package complete; leak-and-licence-auditor passed; the director picked the slot.

## Common mistakes

- Converting the frame rate or exporting at a rate that differs from the sequence.
- A limiter ceiling at -0.1 dB (R-SND-39).
- Uploading a subtitle file or a separate caption track against R-DEL-04.
- Using the episode end card on a vertical short (R-DEL-07).
- Releasing without the private-link check.

## Evidence limits

Master size is deduced from what the platform lists; DOAC's codec, bitrate, preset, colour space and limiter are not stated by any source. Loudness values are platform-copy measurements; true peaks vary by episode (about -3 to -0.9 dBTP).
