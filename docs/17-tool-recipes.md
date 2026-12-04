---
title: "17. Tool recipes"
summary: "Every tool recipe in the evidence base, in order of use, each labelled as DOAC's own method (process level only), derived from DOAC measurement, or an outside rebuild with another editor's own settings. Includes a neutral table of tools you can use."
status: "Unofficial independent study. Draft for contributors. Every numeric value in recipes T1 to T25 is an outside editor's setting, never DOAC's."
evidence tier mix: "B for the insider's process-level methods (P1-P6); A or B for derived recipe L12; C for all outside rebuilds (T1-T25) and for the tools table"
---

# 17. Tool recipes

Unofficial, independent study of the Diary of a CEO (DOAC) format. Related chapters: [05 cold-open trailer](05-cold-open-trailer.md), [07 captions and typography](07-captions-typography.md), [08 graphics](08-graphics.md), [09 B-roll, stills, archive](09-broll-stills-archive.md), [10 sound](10-sound.md), [11 colour and look](11-colour-and-look.md), [16 QA checklist](16-qa-checklist.md). Reusable overlay components live in [../components/](../components/) and the design tokens in [../design/](../design/).

## Goal
Give the editor every tool recipe in the evidence base, in the order you would use them, each labelled by how much it is DOAC's own.

## Time budget
Not stated for any recipe. The insider's whole trailer budget is about 2.5 days (R-ROL-01).

## Evidence
Three kinds, never mixed.
- **DOAC method** = described by the insider, process level only, no values [B].
- **Derived** = built from DOAC measurement, method unknown [A or B as marked].
- **Outside rebuild** = another editor's own settings, which are THEIR values and never DOAC's [C].

The insider names the tools (Premiere Pro, After Effects, Photoshop, an AI voice service, licensed music libraries, Notes on iPad, Pages, Google Docs) and says AI is in every trailer, but no plug-in, preset or number from DOAC's project files exists (R-TOOL-01, R-TOOL-03). "(?)" marks a value the source read doubtfully.

Recipe ids (P1, T5, L12) match the recipe numbering of the research. Short source codes (3v4N, mkpt1, mkpt2, 4tpm, OZv9, 4xBk, IT2, DeDV) are explained, with the public video ids, in [18 glossary and sources](18-glossary-and-sources.md).

**Every recipe value in this chapter is an outside rebuild, not DOAC's.** The only things DOAC's own side supplies are the process-level statements marked "DOAC method" and the measured pictures behind the "derived" recipe. Where a recipe names a font that is not open-licence, substitute one of Inter, Instrument Serif, Archivo, Oswald, Lora, JetBrains Mono or Bebas Neue and say so in your delivery notes. No font file ships with this repository.

## Inputs

### Tools you can use
These are classes of tool, not DOAC's confirmed stack. The insider confirms only Adobe Creative Cloud (Premiere Pro, After Effects, Photoshop) as the build tools. Everything else is your choice.

| Tool | Use it for | Notes |
|---|---|---|
| ffmpeg (with ffprobe) | Format and frame-rate checks, audio extraction, loudness measurement, contact sheets, trimming a trailer for the QA script, size limits | Required by `qa/doac_qa.py` (see [16 QA checklist](16-qa-checklist.md)). Free |
| A licensed non-linear editor (Adobe Premiere Pro, or DaVinci Resolve) | The dialogue foundation, cut rhythm, captions, mixing, transcripts, markers | The insider builds in Premiere Pro [B] (R-TOOL-01). Recipes T1-T11 and T22-T24 are Premiere or Resolve work |
| After Effects (or an equivalent compositor) | B-roll animation, VFX, roto, transitions, glow, keyed cut-outs | The insider names After Effects for B-roll animation and VFX [B]. Recipes T12-T20 |
| DaVinci Resolve | Marker-based story selection, grade | One outside teacher uses it for selects (T22); not DOAC practice |
| CapCut | Quick captions and vertical cuts for shorts | Not named by any DOAC source; a convenient way to build the vertical short styles in [13 clips and shorts](13-clips-and-shorts.md) |
| An HTML-to-video renderer | Transparent overlays from HTML and CSS (caption stacks, name cards, number cards, progress bars) rendered to a video with alpha | Fits the component library in [../components/](../components/); the same overlay can be drawn in any compositor |
| Python with Pillow and OpenCV | Drawing captions frame by frame, finding the face so captions sit clear of it (Haar cascade or similar), batch checks | `qa/check_design.py` will check overlay specs against the component library ([../qa/](../qa/)) |
| A speech-to-text service | Transcripts, word timestamps, caption timing, transcript reading before story work | Any service with word-level timestamps; the Premiere Text panel also transcribes (T2, T11) |
| A licensed music library | Genre-first music search for the trailer bed and the hit | The insider names licensed libraries, genre first, 50-60 tracks auditioned (R-SND-01 to R-SND-03); see [10 sound](10-sound.md) |

### What the recipes assume
- A build tool: Premiere Pro as the build tool (insider, R-TOOL-01); After Effects for B-roll animation and VFX (insider, 4xBk c10.7).
- The research sheet, full transcript and recording (the pre-edit story-work chapter).
- For outside rebuilds: the plug-ins and accounts named in each recipe. None of them is confirmed as DOAC's.

## Steps
The recipes run in order of use. Ids (P1, T5, L12) match the recipe numbering of the research.

### Phase A. Story, selects and set-up

1. **P1. Story-first selects. DOAC method [B].** (a) Receive the finished recording (2-2.5 h) and the research sheet; read the whole transcript (iPad highlights, a notes page, a document where chosen lines are typed in order). (b) Old way: copy every good moment to a second sequence and listen; newer: a teammate cuts the pod to about 1 hour of soundbites without a story. (c) Pick the template (problem-cost-solution; risk-repercussions-what can you do; bottom-to-top journey) and the emotional target per guest. (d) Build the dialogue foundation in Premiere and cut to about 90 s (2024 figure; current trailers run 1:40-2:15); then music, sound design, B-roll, text, "ratios"; review chain; release; start the next trailer next day (about 2.5 days per trailer). (R-TOOL-02, R-TOOL-05)
2. **P2. Genre-first brief. DOAC method [B].** Name a genre or two; list its codes (fonts, B-roll, music); have the text assistant collect posters and stills of that genre and reproduce the text style (analog password block reveal for a spy look; redaction bars for an exposé look).
3. **T11. Premiere transcript-first workflow. Outside rebuild [C]** (4tpm, mkpt1). (a) Text panel, Transcript tab, transcribe the sequence (speaker reads "Unknown"). (b) Export for an LLM: three-dot menu, Export, Export to text file. (c) Her layout: Main Comp (multicam), Soundbites (3-10 s clips, 4-5 min from a 1 h 40 episode), Trailer Base, Trailer, Trailer Broll; up to about 12 video and 9 audio tracks; dialogue on A1-A3; a top clip named for a 2.76 PNG (probably a cinema-bar overlay (?)). (d) mkpt1 pastes DOAC intro transcripts and the episode transcript into an LLM assistant, asks for a structure and clips, watches the full episode, colour-labels good clips and verifies. The insider advises against this: do not hand an AI the transcript to write the trailer or pick the hook [B] (R-TOOL-04, R-STO-02). Use T11 steps (a) and (b) for reading, not step (d) for story.
4. **T22. Resolve marker workflow. Outside rebuild [C]** (OZv9 teacher, audio only, no clicks or shortcuts named; he did not work on DOAC). (a) New timeline, drop in the full podcast, keep it in a "timeline" folder. (b) Play it through without editing; place a marker on every moment that might serve: green = definitely use (statements and answers), orange = maybe (colour name garbled), red = questions; mark funny parts and the slot for a pattern interrupt. (c) Do not touch this timeline; duplicate it, stack the timelines, pull the green moments up from the bottom (original) timeline; the markers stay on the original. (d) Build the trailer on the top timeline. (R-TOOL-15, R-ING-06)

### Phase B. Rough cut and pace

5. **T9. AutoCut silences and podcast multicam. Outside rebuild [C]** (3v4N; AutoCut is plugged by the presenter). (a) AutoCut (Window, Extensions or UXP Plugins), Silences: Entire timeline, In/Out points or Selected clips; tick audio tracks A1-A8; Validate sections (red button). (b) Preset Calm, Measured, Paced, Energetic or Jumpy, or type values: remove silences longer than 350 ms, keep talks longer than 350 ms, padding before 350 ms and after 350 ms (all four read 350, possibly a preset default). Cut and Delete Silences. (c) Add J and L cuts by hand in the intro so no shot sits in silence. (d) Multicam demo (the A-roll duplicated to simulate three cameras): AutoCut, Podcast, Entire timeline, Validate; Speakers, Add Speaker (audio track, name, priority); Cameras, Add Camera (video track, visible speakers); Reaction Shots on (it shows a wide or the non-speaker now and then; off means no maximum shot length); Start Podcast Editing, Disable Unused Clips. Use this on the trailer or hook only; keep natural pauses in the body (R-TOOL-06, R-ING-10).
6. **T24. "ZOOM" adjustment layer as a virtual camera. Outside rebuild [C]** (mkpt2; 3v4N). (a) New adjustment layer named ZOOM with the Transform effect (the layer itself or a null also works). (b) Keyframe Position and Scale, two keys each; the frame reads Position 1920, 927 (?) and Scale about 140 (?); zoom toward the right edge, then move left to make the shot feel busier. (c) He needed it because he had one iPhone angle. (d) Multicam alternative: 3v4N duplicated the A-roll to simulate three cameras and ran AutoCut Podcast (T9 d). DOAC evidence: jump-cut punch-ins inside one shot (McConaughey 8.0 and 9.0 s) and the insider's virtual pan timed to the music; no DOAC scale values exist (R-TOOL-11, R-LOOK-13).

### Phase C. Picture effects and look

7. **T5. Opening pop. Outside rebuild [C]** (3v4N). (a) Project, New Item, Adjustment Layer, over V1 for about 1 s 15 f (nested sequence 00:00:01:15). (b) Effects, Transform on the adjustment layer; Scale key 74.0 at frame 0 to 100.0 about 1 s later; two keys only; right-click both, Bezier; open the velocity graph (velocity 129.9/s seen); Shutter Angle 360 on. (c) Put a Photoshop-generated background still on V3 (Scale key 102.0) and nest the pop on V4 so no black frame shows (R-TOOL-13). (d) Drop the clap SFX at frame 0 and a piano note a little later (levels in [10 sound](10-sound.md)).
8. **T6. 1-2-3 slide-up counter. Outside rebuild [C]** (3v4N). Three text layers "1", "2", "3" in Neulis Sans Extra Bold (his font, not open-licence; substitute Archivo ExtraBold); Transform effect (saved preset "oel transform"): Position Y 567.7 to 540 over a few frames, x 960, Bezier, Shutter Angle 120 then 360; three camera-shutter SFX, staggered, one per digit. Whether this counter exists in the original DOAC clip is his claim only.
9. **T8. Punch-in on one emphatic word. Outside rebuild [C]** (3v4N). Adjustment layer on a higher track; Transform Scale keys (one key 100.1, velocity 5.1/s, Bezier); the word in the accent colour, asterisked. DOAC measured value: a punch-in of 0.5-0.7 s, no scale known (R-CUT-22 [A]).
10. **T7. AI grid behind a roto-brushed speaker. Outside rebuild [C]** (3v4N). (a) Screenshot the original calendar. Hera, Image Reference, upload; prompt (paraphrased): a bigger grid with more cells outside the view, green highlight hidden at first, then highlight Christmas Eve, Christmas Day, Boxing Day and New Year's Day; follow-up: scroll and zoom out a little. (b) Hera export: Resolution 4K, Transparent background Yes, Format MOV, Frame rate 60 (defaults were 1080p, No, MP4, 30). (c) Premiere to After Effects by Dynamic Link (comp "project file Linked Comp 01"): Roto Brush and Refine Edge, version 3.0, Feather 5.0, Contrast 80%, Shift Edge 0%, Reduce Chatter 0%. Render back. (d) Premiere: speaker on V6 above the grid; grid file (`..4k_prores_60_16-9`) on V4, Scale 57, Position 1185.4 / 632.3, Luma Key; nest. (e) Stack four Drop Shadows ("oel shadow" preset): black, opacity 100, direction 0, distance 20, softness 1547 (may be 154.7). (f) Cutaway for the beat: hand, arm and mug from elsewhere, zoomed on an adjustment layer so the mouth does not show; Gaussian Blur on that layer. (g) Adjustment layer above: Transform Scale peak 115.6 with Position keys and Bezier (bell-shaped velocity); Gaussian Blur; Lumetri Color Vignette Amount -0.6, Midpoint 50.0, Roundness 0.0, Feather 50.0. (h) Render In to Out and play. (R-TOOL-10)
11. **T10. Vignette and Lumetri preset. Outside rebuild [C]** (3v4N). A saved Lumetri preset ("oel lumetri", settings not shown) dragged on the footage; vignette Amount -0.6, Midpoint 50, Roundness 0, Feather 50 (R-LOOK-04). Another reading in a second source gives Amount about -5, probably the control's end stop misread. DOAC measured value: a heavy vignette, more on the side or bottom where text will go [A]; no DOAC Lumetri value exists.
12. **L12. Letterbox bars. Derived from DOAC measurement [A on the picture, method unknown].** McConaughey: 60 px bars on 720p, 8.33% of the height each (90 px at 1080p, 180 px at 2160p), animating from 0 to full in 1.32 s, held to 23.48 s, opened over 23.48-26.2 s (no return). Hart ident: 2.76:1 window, 1280 x 464 at 720p, bars 128 px each (17.8%) at 35.76-38.4 s. Use only for a Hollywood actor's hook or ident, and never keep it (R-LOOK-12, R-GFX-27 to R-GFX-30).

### Phase D. Captions and type

13. **T1. Per-word caption stack. Outside rebuild [C]** (3v4N; sequence 1920 x 1080, 29.97 fps). (a) Screenshot the reference text; a font visual-search tool in Adobe Fonts identified Neulis Sans; install via Adobe Fonts (not open-licence; substitute Archivo or Inter). (b) Type the first word; Essential Graphics: Neulis Sans Bold or Extra Bold, fill white #FFFFFF, stroke off, background off, Essential Graphics shadow off. (c) Duplicate the layer for each word and retype (V10 down to V7 for STOP, TAKING, LIFE, SO SERIOUSLY). Stress word Extra Bold and larger; connecting words Medium, Semi Bold or Italic. Vector Motion Scale seen 70.9, 72.0, 73.7, 76.7; Source Text sizes 196 and 161. (d) Colour the accent word with the eyedropper (his pixels about #EF4E6E pink-red, #F52B5B, green #1FFF4E; samples from JPEG frames). (e) Effects, Drop Shadow on one layer: black, opacity 93%, direction 123 degrees, distance 11, softness 18. Copy, select the other text layers, Paste Attributes. (f) Effects, Gaussian Blur: Blurriness 47.0 at the first frame to 0 five to ten frames later; Horizontal and Vertical; Repeat Edge Pixels on; copy to every layer. (g) Stagger start times so each word enters on the spoken word and all end together. (h) One hero word in Lora Bold; use the reference screenshot at partial opacity as a tracing guide, then delete it. DOAC captions pop in at 0-1 frame (R-CAP-33), so this build only supplies the look; the fonts are not confirmed as DOAC's (R-CAP-17, R-CAP-20).
14. **T25. Drop-shadow value sets. Outside rebuild [C].** Text: black, opacity 93%, direction 123 degrees, distance 11, softness 18, copied with Paste Attributes. Nested grid: black, 100%, direction 0, distance 20, softness 1547 (maybe 154.7), stacked four times. Icons in an AE bubble: black, 100%, direction 135 degrees, distance 9.0, softness 26.0, Shadow Only off. DOAC measurement for captions: a soft dark shadow of about 3-4 px, offset down-right, no outline [A] (R-CAP-30, R-TOOL-08).
15. **T2. Create captions from the transcript. Outside rebuild [C]** (4tpm). (a) Select the "Trailer Base" sequence; Window, Text, Transcript; transcribe; CC icon, Create captions. (b) Dialog: Caption preset Subtitle Default; Format Subtitle; Stream None; Style None; Layout Single Line; Maximum length 20 characters (default 42); Minimum duration 3.0 s (default); Gap between captions 0 frames; Remove Punctuation ticked. (c) Select all caption clips; Graphics and Titles, Upgrade Caption to Graphics. (d) Restyle in Essential Graphics (hers: red italic heavy condensed keyword, small white italic). (R-TOOL-07)
16. **T3. Blur-in. Outside rebuild [C]** (4tpm). Effects, Video Effects, Blur and Sharpen, Gaussian Blur on the text layer; at the clip start click the Amount stopwatch, Amount about 20; a couple of frames later Amount 0 (Uniform Blur ticked, Edge Behaviour Repeat Edge); select both keys, right-click, Easy Ease. For 3v4N's values see T1 (f). DOAC measured: resolve over 4-12 frames, 15-20 only for a quiet opener [A] (R-CAP-35, R-TOOL-09).
17. **T4. Highlighter swipe. Outside rebuild [C]** (4tpm). Not a DOAC device (R-CAP-32 matches only a red slab). (a) Project panel, New Item, Color Matte, yellow, on the track directly above the text. (b) Blend Mode Multiply (it only shows on light backgrounds). (c) Motion: untick Uniform Scale; her example Scale Height 26.6, Scale Width 77.5, Position 1891.5 / 1207.5, anchor 1920 / 1080 (so the sequence is probably 3840 x 2160 (?)). (d) Crop, stopwatch on Crop Right: first key 100, a couple of frames later 0.
18. **T19. Full-screen word-by-word caption. Outside rebuild [C]** (mkpt2). Adjustment layer with Lumetri Exposure keyed down to dim the picture; Cmd/Ctrl+T per word, Montserrat Black, all caps, white #FFFFFF, no stroke; scale lines 1-3 to about 136% and the last word to about 270% so every line ends on the same right edge (block about 92% of frame width and 89% of height); one word blue (about #1B9BF0, eyeballed); stagger layer starts by ear; optional Animation Composer text "In" preset with Stagger Ascending. Text on a path: Text layer, Path Options, Path = Mask 1.

### Phase E. AI footage and After Effects builds

19. **P3. AI intro card. DOAC method [B].** About 10 s. Type the exact lines yourself; run several AI voices; stitch the most natural bits; never one voice (R-BRL-23, R-QA-15).
20. **P4. AI costume gag with a grade match. DOAC method [B].** Choose a light, beat-driven moment; generate costume variations of the host's shot (five); lower the lighting and add a little blue to the real footage; cut exactly on the beats, one costume per beat (R-LOOK-16, R-LOOK-20, R-BRL-22).
21. **P5. AI B-roll and stock. DOAC method [B].** Generate Hollywood-style scene footage where a shoot is out of budget (about 10 s); add some animation; justify every stock clip and enhance it; the crash zoom on the host's eye in the Jacobsen trailer was done by hand over hours (R-LOOK-17, R-LOOK-18, R-LOOK-19, R-BRL-20, R-BRL-21).
22. **T12. Robot transition and TV-static degrade. Outside rebuild [C]** (mkpt1, mkpt2; comp "Robot intro rec" 3840 x 2160, 29.97 fps). (a) Style swap: Export Frame at the first frame of the section; Google AI Studio, Playground, Nano Banana Pro (gemini-3-pro-image-preview); upload; prompt: front view, same composition, "Photorealistic, high quality, 8K, cinematic lighting, sci-fi style"; Aspect 16:9, Resolution 1K, Temperature 1; Run. (b) Render the section; Higgsfield, Video, Edit Video: reference video plus the AI image plus the prompt; model Kling Motion Control, orientation Video, quality 1080; download; in Premiere right-click both clips, Replace With After Effects Composition. (c) Both clips start and end on the same frame. On the AI layer add CC Radial ScaleWipe, Completion 100% to 0% over about 6 frames. (d) Runway ML, Remove Background: click the subject, Include and Exclude to fix the mask, Done Masking, Export; same for the robot. In AE add Keylight 1.2 to both; label layers (orange real, blue robot); start the robot a few frames behind. (e) Duplicate the robot layer, Pre-compose; inside add Card Wipe, Transition Width 100, Transition Completion 50%; disable the bottom layer inside; in the main comp move the 50% key a few frames later and set 100%. (f) Layer, New, Null Object; pick-whip all layers to it; P then Shift+S; two keys on Position and Scale about 10 frames apart; Scale about 130%; Easy Ease. (g) New adjustment layer: Mosaic 533 x 520 blocks, Sharp Colors on; Grid, Size From Width and Height Sliders, Width 4.0, Height 5.0, Border 1.0, Opacity 100%, Blending Mode Hard Light, Invert off; CC Lens, Center 1920,1080, Size 500 to 143 to 191 (about 10 and 13 frames apart), Convergence 100; layer opacity 0% to 100% a couple of frames after its first frame. (h) Last adjustment layer: Brightness and Contrast, Option-click the Brightness stopwatch, expression `wiggle(8, 5)` (base Brightness about -4 (?)). Ramp a degrade layer in only after the new picture is fully visible (R-LOOK-21, R-GFX-55 [C]).
23. **T13. Second AI shot. Outside rebuild [C]** (mkpt2). First frame of the robot clip into Nano Banana Pro (Aspect Auto, Resolution 1K, Temperature 1), prompt "act as if you are pressing a transparent floating download button"; then Higgsfield, Create Video, Google Veo 3.1, Frames mode with a start frame, scene prompt (front view, straight-on camera, robot on a futuristic metallic couch, photorealistic, 8K, cinematic lighting, sci-fi), Quality 1080p, 16:9, 4 s, Generate (58 credits), Multi-shot mode off; copy the earlier adjustment layers onto the new clip and nudge position and rotation.
24. **T14. Comic cutout with an arrow pop. Outside rebuild [C]** (mkpt2). Nano Banana Pro prompt of comic-book keywords (halftone dots, bold ink outlines, cel shading, pop-art, warm orange-yellow backlight, vintage print, crosshatch, 1980s graphic novel) plus "video editor" bottom-left in a comic font, Resolution 1K, Aspect Auto; hard cut with a sound effect; arrow image: Position, Scale, Rotation keys, copy the start values a few frames later so it pops from the bottom-left, Opacity 0 to 100, select all keys, F9 (Easy Ease), graph editor fast start, slow end.
25. **T15. Hand-drawn highlight loop. Outside rebuild [C]** (mkpt2). Pen tool, rough rotated ellipse, no fill, yellow stroke width about 8; Deep Glow 2 (Glow Mode Exponential, Blend Mode Screen, Exposure 0.10, Radius 100 in the frame, spoken 200); Roughen Edges (Edge Type Roughen, Border 5.90, Edge Sharpness 1.00, Fractal Influence 1.00, Scale 225, Stretch 0, Complexity 10, Evolution 0); Add, Trim Paths, End 0 to 100, Easy Ease, reshape in the graph editor (steep S curve). Do not draw it as a perfect ellipse.
26. **T16. Paper-rip reveal. Outside rebuild [C]** (mkpt2). Green-screen paper pack: trim to where the rip starts and ends, split at the end; pre-compose the comic and its background; Keylight on the pack with the green maxed; duplicate the comic layer and add a second Keylight for the blue panel so the portfolio shows through; scale the portfolio in on the stat during the rip (Easy Ease, graph editor). Fix seasonal decoration in a test screenshot first.
27. **T17. Whiteboard spotlight. Outside rebuild [C]** (mkpt2). Adjustment layer plus Lumetri Color; pen-tool shape around the board; Mask Inverted; Exposure -1.7 while styling; Mask Expansion 30 px; Mask Feather large (about 220 px (?)); keyframe Mask Path to follow the board; Exposure keys 0, -2.5, 0.
28. **T18. Polaroid pop-ups. Outside rebuild [C]** (mkpt2). Photo-frame PNG with each photo masked into it, pre-compose each pair (three); Runway Remove Background on the person and couch, Keylight, place above so photos rise from behind the couch; keyframe Scale and Position with rotation and size variety, staggered, then paste the keys reversed for the exit. The DOAC body photo card is a different build (see [12 full episode](12-full-episode.md), step 13).
29. **T20. Thought-bubble with orbiting camera. Outside rebuild [C]** (mkpt2). (a) Paper grid background plus four icon PNGs; pen-tool bubble (an icon-site bubble only as a tracing guide); track-matte the paper to a filled copy; blue outline (about #2D8CE8, eyeballed). (b) Hand Drawn Effect preset (Effects and Presets, search "draw", Animation Presets, Image - Creative): Overall Displacement 8.00, Rough Edges 30.00, Effect Speed 8.00, Wiggle Amount 1500.00, Low Frequency Amount 8.0 Size 50.0 Complexity 2.0, High Frequency Amount 30.0 Size 5.0 Complexity 5.0 (preset defaults, some digits unclear). (c) Stars stock video behind (from a paid stock library). Text on a path: Montserrat Medium, about 254 px, white caps. (d) Deep Glow on text and stroke, low exposure and high radius: bubble layer Exponential, Screen, Radius 264.00, Exposure 0.30 (spoken about 150). Icon drop shadow: black, 100%, direction 135 degrees, distance 9.0, softness 26.0. (e) Animation Composer: preset Ease Fade Separately 3, click In (Shift Transition, Opacity 0%, Reversed Order off). (f) Four surrounding bubbles: copy the pre-comp, 3D layer switch on, push far to the side, tint red, green, purple, orange; dark solid with an inverted, feathered ellipse mask as a vignette; effects adjustment layer with CC Lens, Brightness and Contrast with the wiggle expression, and a Gaussian Blur masked to keep the centre sharp. (g) 3D camera: keyframe Position, Point of Interest and rotations; Zoom 5333.3 px (the 50 mm preset in a 3840 comp, inference), Blur Level 100%, Iris Shape Fast Rectangle; one long zoom out at the end; the graph editor sets each move's speed to the voice. (h) Colour-cycling outline: open the bubble pre-comp, Effects, Fill colour, Option-click the stopwatch, paste an LLM-written expression: `b = sin(freq * time * PI * 2 + 4.188) * 0.5 + 0.5`, returning `[r, g, b, 1]` (the r and g lines are off-screen; 4.188 is two thirds of 2 PI, so a 120 degree offset per channel is probable). Asking an LLM for expressions in plain English is the presenter's claim, with a hype caveat (R-TOOL-14).

### Phase F. Transitions and music

30. **T21. Animation Composer transitions. Outside rebuild [C]** (4tpm). Install the Mister Horse Animation Composer plug-in (the spoken name was Premiere Composer); open the Transitions folder; drag a preset onto a cut at an emphasis point only. Her two uses: a zoom-out transition after the B-roll setup and a whip pan on a host question. DOAC defaults to hard cuts (R-GFX-52 [A]); no DOAC plug-in is confirmed (R-TOOL-12).
31. **T23. Licensed-library music search inside Premiere. Outside rebuild [C]** (mkpt1). A music-library panel in Premiere: Music tab; mood Suspense; pick one track, three-dot menu, Find similar; Import to timeline at playhead. The insider's named sources are two licensed music libraries, genre first, up to 50-60 tracks auditioned (R-SND-01 to R-SND-03). Full music steps are in [10 sound](10-sound.md).

### Phase G. Release

32. **P6. Monetisation check. DOAC method [B].** Blur risky props; upload to a private link first to see whether YouTube flags it (R-GFX-50, R-DEL-06).

## Decision points

### Method by effect
| Effect wanted | DOAC method | Outside rebuild |
|---|---|---|
| Word-by-word captions | not described (pop at 0-1 frame, measured) | T1, T2, T19 |
| Blur-in | not described (4-12 frames, measured) | T3, R-TOOL-09 |
| Fake second camera | virtual pan on music (insider) | T24, T9 d, R-TOOL-11 |
| AI transition | not described | T12-T14 |
| Music search | genre first, 50-60 tracks | T23 |
| Story selection | read the full transcript, templates (P1) | T11, T22 |
| Letterbox | derived from measurement | L12 |

### Which tool rules to follow (summary of R-TOOL-01 to R-TOOL-15)
| Do | Tier | Rule |
|---|---|---|
| Build in Premiere: dialogue first, then music, sound design, B-roll, text, other aspect versions | B | R-TOOL-02 |
| Use AI as a tool in some element of a trailer, never to replace the story or write the hook | B | R-TOOL-03, R-TOOL-04 |
| Read the whole transcript first; use the Text panel to export | B | R-TOOL-05 |
| AutoCut or silence removal on the hook and trailer only; keep body pauses | C | R-TOOL-06 |
| Make captions animatable graphics (Upgrade Caption to Graphics) | C | R-TOOL-07 |
| Copy one drop shadow to all text layers with Paste Attributes | C | R-TOOL-08 |
| Use transitions only at emphasis points | C | R-TOOL-12 |
| Keep a background still under any clip scaled below 100% | C | R-TOOL-13 |
| Keep the original timeline untouched in the marker workflow | C | R-TOOL-15 |

### Tools named across the sources
Paid asset libraries are not named here; wherever a source names one, it appears as "a licensed music library" or "a paid stock library".

| Tool | Used for | Used by | Source and tier of the claim |
|---|---|---|---|
| Premiere Pro | the trailer build, captions, mixing, transcripts | DOAC (insider); all outside editors | IT2 #62; 4xBk c10.7 (B) |
| After Effects | B-roll animation and VFX, roto, transitions | DOAC (the B-roll and animation role, insider); mkpt, 3v4N | 4xBk c10.7; IT2 #62 (B); mkpt and 3v4N values (C) |
| Photoshop | generated stills, backgrounds | DOAC (named); 3v4N background still | IT2 #62 (B); 3v4N @0:02:28 (C) |
| DaVinci Resolve | marker-based story selection | OZv9 teacher (not DOAC) | OZv9 @0:57:05 (C) |
| An AI voice service | AI voice-over for intro lines | DOAC (named, use implied); mkpt1 | IT2 #62 (B); mkpt1 @0:14:22 (C) |
| Licensed music libraries | licensed music; mood and genre search, Find similar, Search by video (panel inside Premiere) | DOAC (named, two libraries); 4tpm, OZv9, mkpt1 | IT2 #62 (B); mkpt1 @0:10:22 (C) |
| A paid stock library | music, SFX, stock video (stars) | 4tpm ("personal favourite"); mkpt2 | 4tpm @0:06:37 (C) |
| Free SFX sources (freesound.org, YouTube audio library, Pixabay) | SFX | 4tpm; 3v4N (clap, piano note) | 4tpm @0:14:30; 3v4N @0:02:28 (C) |
| Notes on iPad, Pages, Google Docs, Word | reading the transcript, writing the script and intro lines | DOAC (insider); Word in 4xBk | IT2 #62; 4xBk c10.2 (B) |
| Adobe Podcast, Enhance Speech | voice clean-up | 3v4N editor | 3v4N @0:01:35 (C) |
| AutoCut (Silences, Podcast) | silence jump-cuts, multicam | 3v4N editor | 3v4N @0:00:20 (C; plugged) |
| Hera | AI motion graphic (calendar grid) with transparent export | 3v4N editor | 3v4N @0:07:04 (C) |
| Roto Brush 3.0 | speaker cut-out in After Effects | 3v4N editor | 3v4N @0:07:44 (C) |
| Runway ML, Remove Background | green-screen cut-out of a person | mkpt1, mkpt2 | mkpt1 @0:20:00 (C) |
| Keylight 1.2 | key out the green | mkpt1, mkpt2 | mkpt1 @0:20:00 (C) |
| Nano Banana Pro (Google AI Studio) | restyle a frame, comic image | mkpt1, mkpt2 | mkpt1 @0:16:22 (C) |
| Higgsfield with Kling Motion Control or Google Veo 3.1 | AI video from a frame | mkpt1, mkpt2 | mkpt1 @0:18:15; mkpt2 @0:26:40 (C) |
| An LLM assistant | intro structure, intro script, After Effects expressions | mkpt1, mkpt2 | mkpt1 @0:07:22 (C); the DOAC insider advises against AI scripting (B) |
| A second LLM chatbot | OZv9 slide text; mkpt1 calls it "robotic" for copy | OZv9, mkpt1 | OZv9 @0:05:42 (C) |
| A dictation tool | dictation of prompts | mkpt1 | mkpt1 @0:07:22 (C) |
| Deep Glow 2, Roughen Edges, Trim Paths, CC Lens, CC Radial ScaleWipe, Card Wipe, Mosaic, Grid, Brightness and Contrast | effects named in the AE builds | mkpt1, mkpt2 | values in T12-T20 (C) |
| Mister Horse Animation Composer (Premiere Composer) | transitions, text-in presets | 4tpm; mkpt2 | 4tpm @0:13:02 (C) |
| Adobe Fonts Visual Search | identify a font from a screenshot | 3v4N editor | 3v4N @0:02:48 (C) |
| Lumetri Color | vignette, exposure, spotlight | 3v4N editor, mkpt2 | 3v4N @0:08:45; mkpt2 @0:34:41 (C) |
| Premiere generative extend | hold a shot and stretch music | DOAC (insider) | DeDV #62 @0:52:56 (B; transcript garbled) |

## Checks before you move on
- [ ] For every recipe you use, you know its label: DOAC method, derived, or outside rebuild.
- [ ] No value from T1-T25 is quoted to anyone as DOAC's own (R-TOOL rules; the "Do not" list of the look research).
- [ ] No AI wrote the story or the hook; AI footage is animated and graded (R-TOOL-04, R-LOOK-16, R-LOOK-17).
- [ ] Any transition is at an emphasis point, not on every cut (R-GFX-52).
- [ ] Degrade layers ramp in only after the new picture is fully visible (R-GFX-55 [C]).
- [ ] No black void behind a clip scaled below 100% (R-TOOL-13 [C]).

## Common mistakes
- Citing any value in T1 to T23 as DOAC's own.
- Applying one LUT to every episode, adding grain to the interview, or colour-matching broadcast clips (R-LOOK-02, R-LOOK-10, R-LOOK-05).
- Dropping raw stock in, or leaving AI footage static next to real footage (R-LOOK-18, R-LOOK-16).
- Handing an AI the transcript to write the trailer or choose the hook (R-TOOL-04).
- Using a transition on every cut (R-TOOL-12).
- Drawing a highlight loop as a perfect ellipse (T15).

## Reference frames
No images ship with this repository. These frames are from outside videos, not DOAC footage; each shows a rebuild's settings, not DOAC's.

| Source | Time | What it shows | Rules |
|---|---|---|---|
| 3v4N4BwNnvk (outside rebuild, 3v4N) | 0:02:20 | OUTSIDE REBUILD, Recipe T5: Effect Controls with the Transform effect on an adjustment layer and a Scale keyframe; the adjustment layer sits above the V1 clips | T5 |
| 3v4N4BwNnvk | 0:03:50 | OUTSIDE REBUILD, Recipe T1: Drop Shadow at opacity 93%, direction 123 degrees, distance 11, softness 18; the STOP, TAKING, LIFE, SO SERIOUSLY layers stacked on V10-V7. Not DOAC's values | R-TOOL-08, T1 |
| 3v4N4BwNnvk | 0:08:45 | OUTSIDE REBUILD, Recipes T7 and T10: vignette Amount -0.6, Midpoint 50, Roundness 0, Feather 50 | R-LOOK-04 |
| 4tpm7mgeChU (outside rebuild, 4tpm) | 0:08:28 | OUTSIDE REBUILD, Recipe T2: Create captions with Subtitle Default, Single Line, maximum 20 characters, minimum 3.0 s, gap 0 frames, Remove Punctuation ticked | T2 |
| mkptFpHmneg (outside rebuild, mkpt1) | 0:25:00 | OUTSIDE REBUILD, Recipe T12: After Effects effect stack on the robot-transition adjustment layer: Mosaic 533 x 520, Grid, CC Lens (size 143.0 at this frame) | R-LOOK-21, T12 |

## Gaps
- No DOAC project file, plug-in name or preset is documented. The insider names only Adobe CC, an AI voice service and the music libraries.
- Nobody has checked whether any of the eight openings carries AI footage, although the insider says AI is in every trailer; stills cannot tell AI from stock.
- The values of "perfect imperfection" (blur size, focus-pull time, Dutch-angle degrees, virtual-pan travel) are neither given nor measured beyond Tomlinson's reveal of about 4 s. Craft default [C]: use short, single-axis moves and judge by eye.
- Whether the rebuilt 1-2-3 counter and the AI calendar grid exist in the original DOAC clip is the presenter's claim; the original was not measured separately.
- Two readings disagree: Deep Glow Radius 100 or 200 (T15), vignette Amount -0.6 or -5 (T10).
