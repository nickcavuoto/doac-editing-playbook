---
title: "Playbook: export and delivery (specs per product and platform)"
summary: "One table of frame rate, size, loudness, ending and release steps for every product (trailer, 9:16 trailer, episode, clip, short, carousel, thumbnail), with the measured value, the craft default where nothing is measured, the commands that check a file, and the private-link release routine."
status: "working draft, unofficial independent study"
evidence tier mix: "Frame rates, delivered sizes and loudness are A or B, measured on platform copies, not DOAC masters. Release slot and package contents are A. Every codec, bitrate, colour-space, vertical size, carousel size and archive default is C and says so; no source states DOAC's master settings."
---

# Playbook: export and delivery

> Unofficial independent study. Every measured value comes from a copy that a platform re-encoded; the DOAC masters are not available. Where this playbook gives a codec, bitrate or size for a product nobody measured, it is a craft default (tier C) and you should replace it with your own house standard. Platform limits change: look up the platform's current spec before you upload.

**What you will make.** A delivery folder per product: the picture file, a measurement report, the packaging, and a one-page log. Full chapter: [15 Export and delivery](../docs/15-export-delivery.md). Skill: [doac-export-delivery](../skills/doac-export-delivery/SKILL.md). Gate: G5 in [production-process](production-process.md) and [`../process/AGENTIC-PROCESS.md`](../process/AGENTIC-PROCESS.md).

## Specs per product

| product | frame size and rate | audio | ending | rules and tier |
|---|---|---|---|---|
| 16:9 trailer, 2025-26 look | UHD 3840x2160 master; 24, 25 or 30 fps (measured 25; any of the three passes the QA script) | about -15 LUFS integrated (range -14.8 to -15.9 on the 150 s opening file; -15.1 to -16.0 on the trailer picture alone), LRA 4-8, true peak at or below about -0.5 dBTP | picture 99.6-135.4 s counted to the last picture frame; hard cut to black on the boom, black 3-5 s (1.4 s minimum) | R-ING-01, R-ING-02, R-TRL-01, R-TRL-53, R-TRL-54, R-SND-37 [A] |
| 16:9 trailer, 2024 look (one measured clip) | as the 2025-26 look | about -17 LUFS on the 150 s file, -18.9 on the trailer window (one clip; do not use as the target) | about 90 s (89.0 s), open loop, boom, 3.04 s of black; `doac_qa.py --mode current` fails only the length check, which is expected ([the three looks](../docs/01-format-overview.md#the-three-looks)) | R-TRL-03 [B], R-FMT-02 |
| 16:9 trailer, 2022 look | 1080p measured ceiling | about -14 to -17.5 LUFS across the two measured | 7.3 s bumper, 0.7 s black, 57-60 s of trailer, finished ending, black at least 1.2 s | R-TRL-02, R-TRL-60 [A] |
| 9:16 trailer | 1080x1920, same rate as the master [C] | same targets as the 16:9 trailer [C] | same hit and black; re-place captions in the safe zones | R-DEL-08 [C]; [trailer-9x16](trailer-9x16.md) |
| full episode, 16:9 | UHD 16:9, end card baked in, body full frame with no letterbox | about -16 to -17 LUFS integrated (whole episode -16.5, LRA 9.4), true peak at or below about -1 dBTP; host message and sponsor reads up to 3 LU hotter; closing shot and end card about -20.7 LUFS | static end card about 9.3 s | R-DEL-01, R-DEL-02, R-EPI-16, R-EPI-17, R-EPI-19, R-SND-40 [A/B] |
| Clips-channel clip, 16:9 | the measured 2022 files are 1280x720; deliver at your episode master or 1080p [C] | speech-only -17 to -19 LUFS, no bed; end card 4-5 dB louder | hard cut to a 9.5 s end card; no host sign-off | R-CLP-07, R-CLP-09, R-SND-41 [A/B] |
| vertical short | 9:16; measured copy 608x1080, AV1, 24 or 30 fps; deliver 1080x1920 [C] | -17.5 LUFS (LRA 2.3) and -15.0 (LRA 6.3) measured | its own end treatment: a 4.35 s "Watch Now" overlay or a persistent logo bug, not the episode end card | R-DEL-07 [B]; loudness from the short table in reference/sound-and-music.md (two files) |
| carousel | 1080x1350 or 1080x1920 stills [C] | none | last slide leaves the loop open | [carousels](carousels.md) [C] |
| thumbnail | 1280x720, black or near-black ground | none | none | R-PKG-02 [A] |

If the episode was shot in a UK studio set the sequence to the source rate (25 fps; the interpreted overseas episode measured 24 fps) and apply no frame-rate conversion (R-ING-01 [A]). The frame rate you choose is yours; DOAC's own native rate is unknown.

## Step 1. Lock the rate and size before the first export [A]

Set the sequence to the master (UHD for current work, 1080p when matching a 2022 look), the frame rate of your footage and the product's aspect ratio. Export from the sequence at the same rate with no scaling and no conversion (R-ING-01, R-ING-02).

## Step 2. Export [C]

Use a high-quality H.264 or HEVC export, or a mezzanine such as ProRes if another transcode follows. Look up the platform's current recommended bitrate for your size and rate; none is given in any source. Audio is 48 kHz stereo, AAC for the upload file, with a true-peak ceiling of about -1 dBTP so the lossy encode has headroom (R-SND-39 [C]; an outside rebuild uses -0.1 dB, hotter than any measured DOAC file). Colour is Rec.709 SDR unless you know otherwise.

## Step 3. Measure the file you will upload

```bash
# size, rate, codec
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,codec_name,duration -of default=nw=1 final.mp4
# integrated loudness, loudness range, true peak
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 14
# trailer metrics against the eight measured openings (trim the file to picture end plus the last black first)
python3 qa/doac_qa.py trailer.mp4 --mode current --thr 0.06 --out report.json   # --thr 0.06 only for a one-camera edit; multi-camera: default 0.30
```

A QA FAIL is a prompt to look, never a verdict (R-QA-20). Read levels off the exported file, never off an outside tutorial's gain dialog (R-SND-35 correction).

## Step 4. Assemble the release package [A] (R-DEL-05, R-PKG-28)

Thumbnail, title, description with chapter timestamps, tags and end-screen plan, published on a Monday or Thursday at about 08:00 UK time (06:00 UK in 2022). The packaging steps are in [thumbnails](thumbnails.md). Upload no subtitle file; auto captions only [B] (R-DEL-04). Publish dubbed audio tracks when they exist and tell viewers how to switch [B] (R-DEL-03, R-GFX-51).

## Step 5. Private-link check, then release [B] (R-DEL-06, R-QA-19)

Upload to a private link first and see whether the platform flags monetisation; asterisk swear words in captions (R-CAP-41). Keep the trailer away from the guest until release (R-QA-22). After release read the retention curve first, then the comments on every platform the next day, and change what repeats (R-QA-08).

## Step 6. Archive [C]

Keep a lossless archive of the locked timeline and graphics project files, the plan files (`brief.json`, `story-plan.json`, `cut-plan.json`, `overlays.json`, `sound-plan.json`, `broll-plan.json`, `qa-report.json`) and the run ledger. Suggested name: `<episode>_<product>_<ratio>_<fps>_v<NN>.mp4`. No source documents DOAC's folder structure, naming or proxies.

## Checks

- [ ] Frame rate equals the sequence rate; no conversion (R-ING-01).
- [ ] Size and aspect ratio match the product row above.
- [ ] Integrated loudness and true peak read off the exported file, in range for the product.
- [ ] Trailer ends on black for 3-5 s; QA report saved.
- [ ] Package complete; slot chosen; private-link check done.
- [ ] Nothing in the file or package states a master codec, bitrate or limiter as DOAC's.

## Common mistakes

- Quoting a codec or bitrate as DOAC's (none is stated).
- Using the 2022 file specs for a current episode, or the episode end card on a short (R-DEL-07).
- Assuming a quiet master will be turned up by the platform; it will not.
- Writing a value for the "ratios" pass (R-DEL-08); build a 9:16 as an adaptation and say so.

## Evidence limits

Platform copies only; camera package, project rate, colour space and master codec are unknown. Instagram and TikTok delivery is unmeasured; use each platform's own spec. Everything in Step 2 and Step 6 is a craft default.

Related: [qa-and-review](qa-and-review.md), [sound-design-and-style](sound-design-and-style.md), [shorts-9x16](shorts-9x16.md).
