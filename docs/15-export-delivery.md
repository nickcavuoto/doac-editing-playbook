---
title: "15. Export and delivery"
summary: "Frame rate, size, loudness and release steps that DOAC's delivered files measure, plus clearly labelled craft defaults for codec, bitrate, colour space and archive, which no source states."
status: "Unofficial independent study. Draft for contributors. Thin evidence: all numbers come from YouTube-delivered copies, not from DOAC's masters."
evidence tier mix: "A and B for frame rate, size and loudness on platform copies (as marked per step); C for every codec, bitrate, limiter, colour and archive default"
---

# 15. Export and delivery

Unofficial, independent study of the Diary of a CEO (DOAC) format. Tiers: A = measured on two or more real DOAC files; B = one file or one insider statement; C = craft default, not DOAC evidence. Related chapters: [10 sound](10-sound.md), [12 full episode](12-full-episode.md), [13 clips and shorts](13-clips-and-shorts.md), [14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md), [16 QA checklist](16-qa-checklist.md).

Episode codes: ADE Adesanya (2022-03), GRO Grover (2022-05), GRE Greene (2024-03), MCC McConaughey (2025-09), TOM Tomlinson (2025-10), PEA Pearlman (2025-10), HAR Hart (2025-11), ZEL Zelenskyy (2026-10).

## Goal
Hand over files whose frame rate, size and loudness match what DOAC's delivered files measure, and run the release steps the sources document.

## Time budget
Not stated.

## Evidence
Thin. Frame rates, sizes and loudness are measured on YouTube-delivered copies ([A] or [B] as marked). Codec, bitrate, export preset, colour space and limiter settings of the DOAC master are not stated by any source; every step on those is a craft default, tier [C], and is labelled "not DOAC evidence".

## Inputs
- The finished picture and mix: episode, trailer, clip or short.
- The thumbnail, title, description with chapter stamps, tags and end-screen plan ([14 thumbnails, titles and packaging](14-thumbnails-titles-packaging.md)).
- Dubbed audio tracks, if the episode has them.

## Steps

### What DOAC's delivered files measure
1. Set the sequence to the source frame rate: 25 fps for UK-origin episodes (GRE, ADE, GRO, MCC, TOM, PEA, HAR and both Clips files), 24 fps for the interpreted ZEL episode [A] (R-ING-01). This is the rate of the platform re-encode; the camera and project rate are unknown, so the mechanism is [C]. A 2026 rebuild by an outside editor ran at 29.97 fps; DOAC's own native rate for current trailers is unknown (see the gaps in [11 colour and look](11-colour-and-look.md)). Any frame rate the editor chooses is acceptable for your own work; 24, 25 or 30 pass the QA script.
2. Plan a UHD (3840 x 2160) master for current episodes: YouTube lists 1440p and 2160p (VP9) renditions for all six 2024-26 uploads, so the top rendition is 2160p and 1440p is the step below it (R-DEL-01 names both, R-ING-02 names the top one; the two rules agree); the two 2022 uploads top out at 1080p; the 2022 Clips files are 1280 x 720 in the copies measured [A] (R-ING-02, R-DEL-01). Only 720p or 360p copies were available for measurement, so the master size is deduced from what YouTube lists.
3. Deliver the episode as one 16:9 file with the end card baked in [A] (R-DEL-01; the end card itself is R-EPI-16 [B]). Keep the body full-frame with no letterbox (R-EPI-17).
4. Master the interview around -16 to -17 LUFS integrated, true peak at or below about -1 dBTP (the episode shows about -3 dBTP) [B] (R-DEL-02). Whole episode measured at -16.5 LUFS, LRA 9.4 [B] (R-EPI-19).
5. Let the host message and sponsor reads sit about 3 LU hotter (-13.4 to -13.7 LUFS; the Pipedrive read -16.3) and the trailer about 1 LU hotter than the interview (-15.5 against -16.2 to -16.8). One episode, so [B]; other clips go either way (R-SND-40).
6. Master a 2025-26 opening (trailer plus host message) at about -15 LUFS integrated (range -14.8 to -15.9), LRA 4-8, true peak at or below about -0.5 dBTP [A] (R-SND-37, R-SND-38). These figures are from the 150 s opening file; the trailer picture alone reads -15.1 to -16.0 LUFS (qa/trailer_calibration.json), and the QA script's trailer-window peak ranges -0.5 to -5.5 (ffmpeg prints the unit as dBFS; the script reports a true peak when ffmpeg prints one and says "sample peak" when it does not, so re-measure the delivered file; see the peak note in [00 Start here](00-start-here.md#peak-true-peak-and-sample-peak)). Tomlinson is an 8 LU quieter outlier at -23.5 (a quiet 27 s host message is included). 2024 measured -17.0; 2022 -14.1 and -17.5. Delivered true peaks: Greene -2.8, Tomlinson -1.5, McConaughey -1.1, Hart -0.9, Zelenskyy -0.9, Grover -0.7, Pearlman -0.5, Adesanya +0.1.
7. Close the episode quieter: the closing shot and end card measure about -20.7 LUFS [B] (R-EPI-19). Master a Clips-channel clip speech-only at -17 to -19 LUFS with an end card 4-5 dB louder [A] (R-SND-41). Shorts measured -17.5 LUFS (LRA 2.3) and -15.0 (LRA 6.3) [B] (two files, short table in reference/sound-and-music.md; no rule id). These are platform copies; YouTube does not turn up quiet files, so a quiet master stays quiet.
8. Cut a vertical short as 9:16 (608 x 1080 in the measured copy, AV1, 24 or 30 fps) with its own end treatment (4.35 s "Watch Now" overlay or a persistent logo bug), not the episode end card [B] (R-DEL-07). The native master size is not recoverable. See [13 clips and shorts](13-clips-and-shorts.md).
9. Upload no subtitle file; rely on auto captions (the sampled episode has an empty `subtitles` field) [B] (R-DEL-04). Burn captions into trailers and shorts only (R-EPI-10).
10. Publish dubbed audio when it exists (12 dubbed tracks on McConaughey) and tell viewers how to switch (R-EPI-03, R-GFX-51) [B] (R-DEL-03).
11. Before publishing, upload to a private link and check whether YouTube flags monetisation; asterisk swear words in captions [B] (R-DEL-06, R-QA-19, R-CAP-41).
12. Ship the release package together: thumbnail, title, description with chapter timestamps, tags, end screen, on Monday or Thursday about 08:00 UK [A] (R-DEL-05, R-PKG-28).
13. Make platform versions of each trailer in a final pass. The insider calls it the "ratios" pass but never defines it; no size or spec is given, so write no value for it [C] (R-DEL-08). This playbook's standing assumption for your own work is a 16:9 master and a 9:16 vertical cut from the same edit; that is a production choice, not a DOAC measurement.
14. Run the machine QA script on the trailer export before you upload ([16 QA checklist](16-qa-checklist.md), step 1).

### Craft defaults (tier C, NOT DOAC evidence; replace with your own house standards)
15. Export from the UHD sequence at the sequence frame rate, with no scaling or frame-rate conversion. Use a high-quality H.264 or HEVC export (in a YouTube 2160p preset) or a mezzanine such as ProRes if the platform's own transcode will follow. Look up YouTube's current recommended upload bitrate for your frame rate and size; the values change and no source here gives them.
16. Audio: 48 kHz stereo, AAC for the upload file. Set a true-peak limiter ceiling at about -1 dBTP, which leaves headroom for the lossy encode (R-SND-39 [C]; an outside rebuild uses -0.1 dB, hotter than any measured DOAC file).
17. Colour: deliver Rec.709 SDR unless you know otherwise; DOAC's colour space is not known.
18. Keep a lossless archive of the locked timeline and the graphics project files; folder structure, naming and proxies are not documented by any source.

## Decision points
| Situation | Do | Rules |
|---|---|---|
| UK-shot episode | 25 fps | R-ING-01 |
| Interpreted or overseas-shot episode | 24 fps (ZEL) | R-ING-01 |
| 2022-style episode | 1080p is the measured ceiling; bumper and title card | R-ING-02, R-FMT-02 |
| Episode with dubs | Add the notice in the first question and publish the tracks | R-DEL-03, R-EPI-03 |
| Trailer file for the QA script | Trim to picture end plus the last black, no host message | [16 QA checklist](16-qa-checklist.md), step 1 |
| Vertical short | 9:16, own end overlay or bug; match System 1 or System 2 | R-DEL-07, R-CLP-12, R-CLP-18 |
| Instagram or other platforms | No source gives specs; use that platform's own | R-DEL-08 |

## Checks before you move on
- [ ] Frame rate equals the sequence rate (25 UK, 24 for ZEL-type) and no conversion was applied (R-ING-01).
- [ ] 16:9, UHD master, end card baked in (R-DEL-01, R-ING-02).
- [ ] Interview about -16 to -17 LUFS; true peak at or below -1 dBTP; host message and reads about 3 LU hotter (R-DEL-02).
- [ ] Opening about -15 LUFS with LRA 4-8 (R-SND-37, R-SND-38).
- [ ] No subtitle file; dubbed tracks attached if they exist (R-DEL-03, R-DEL-04).
- [ ] Private-link monetisation check done (R-DEL-06).
- [ ] Package complete: thumbnail, title, description with chapters, tags, end screen (R-DEL-05).
- [ ] QA script run on the trailer ([16 QA checklist](16-qa-checklist.md)).

## Common mistakes
- Quoting a master codec, bitrate or limiter value as DOAC's: none is stated by any source.
- Reading loudness off an outside rebuild: its "Peak Amplitude -1.5 dB and -2.5 dB" dialog values are the source files' peaks, not gains to set (R-SND-35 correction).
- Writing a value for "ratios" (R-DEL-08).
- Assuming a quiet master will be turned up by the platform (R-DEL-02).
- Using the 2022 file specs (1080p ceiling) for a current episode (R-ING-02).

## Reference frames
None. This chapter is numbers; the end card that gets baked into the file is described in [12 full episode](12-full-episode.md).

## Gaps
- Master codec, bitrate, loudness target, true-peak ceiling and export presets are unknown; all levels come from the platform copies.
- Camera package, project frame rate and colour space are unknown (only the delivered rate and size are measured).
- Trailer, short and clip delivery to Instagram and TikTok is unmeasured.
- Everything in steps 15 to 18 is a craft default. Replace it with your studio's standard if you have one.
