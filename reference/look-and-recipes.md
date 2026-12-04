---
title: Look And Recipes
summary: Colour/look rules (R-LOOK), tool rules (R-TOOL) and click-by-click recipes from outside rebuilds
status: evidence ledger; every rule carries a tier (A/B/C) and a basis
---

# Colour, look and tool recipes   (SOP sections S11, S17)

## What this chapter covers and how sure we are

Look (S11) rests on measurement: the "Transitions and look" sections of eight real DOAC openings (Adesanya 2022-03, Grover 2022-05, Greene 2024-03, McConaughey 2025-09, Pearlman 2025-10, Tomlinson 2025-10, Hart 2025-11, Zelenskyy 2026-10), two Clips-channel files, and a 2:06:15 full episode (McConaughey, 360p). All grades are judged from 720p H.264 stills, with hex values estimated from compressed frames; nobody had the source files, a scope or a LUT. So the look rules say what the picture does (low-key, vignetted, B&W on a beat), never "apply this LUT". Grain cannot be judged at 720p.
Tools (S17) rest on two kinds of source and the chapter keeps them apart. **DOAC method** = the insider (single insider witness; process-level only, no values): he names Premiere Pro, After Effects, Photoshop, ElevenLabs, Musicbed, Artlist and says AI is in every trailer. **Outside rebuild** = Oskar (3v4N), Maciej Dziuba (mkpt1, mkpt2), the 4tpm editor and the OZv9 teacher: exact values exist, but they are THEIR settings. Nothing in either group is an A-tier fact about DOAC's project files.
Ids R-LOOK and R-TOOL here replace the R-LOOK-01 and R-LOOK-02 numbering used in the clip and short measurements (folded into R-LOOK-01 and R-LOOK-02). Rules on captions, cards and transitions stay in `captions-and-type.md` (R-CAP) and `graphics-and-transitions.md` (R-GFX); this chapter repeats only the values a recipe needs.
Gaps: no source file with a known colour space, no AI-footage check on any of the eight openings, no measured DOAC value for any plug-in. See Open questions.

## Rules

| id | rule | tier | basis | evidence | conditions |
|---|---|---|---|---|---|
| R-LOOK-01 | Light the guest low-key: the face is the brightest thing, the background is darker, cool or neutral, with one warm practical and warm skin. | A | Measured | Greene cool blue-teal shadows and mids, heavy vignette; Hart warm skin on a lilac-grey wall, practical lamp, deep blacks; McConaughey warm tungsten, deep blacks; Tomlinson rust polo on a mid-grey wall, warm lamp; Zelenskyy black void with side light and a rim on the beard; Adesanya cool grey-blue wall, warm brass panel, slightly cyan shadows; Grover near-black set, warm practicals, cool blue jacket; Pearlman neutral, slightly warm, warm sconce. Full McConaughey episode (360p): mean luma 67-86 of 255, 1st percentile 0, 10-26% of pixels under luma 16, 99th percentile 176-194, R minus B +12 to +23, mean saturation 14-26 | Blacks are deep in six clips; Tomlinson and Pearlman lift them. Full-episode numbers are one episode at 8-bit 360p (B for those figures). |
| R-LOOK-02 | Grade each episode to its own set. Do not apply one DOAC LUT. | A | Measured | Clips Adesanya olive-gold panel, grey bookcase, cool-neutral grade; Clips Grover black velvet and blue blazer, black crushed to #000000; openings differ: Greene teal, McConaughey tungsten, Zelenskyy black void, Adesanya cool grey | Within one episode the grade does not drift (McConaughey full: no change between frames at 1500, 2000, 3500, 5000, 6000, 7000 s, B). |
| R-LOOK-03 | Grade a host-to-camera message darker and warmer than the interview: about 30% lower mean luma. | B | Measured, one episode | McConaughey full: host solo intro mean luma 48-51 (RGB about 57,50,45) against 67-69 (78-81,64-66,60-61) for the interview host | Inside the trailers the host shots are graded like the guest (Hart: guest and host set alike). A different dim set (Pipedrive read, mean luma 60) is a different recording (C). |
| R-LOOK-04 | Vignette the interview shots, more heavily on the side or bottom where text will go, and vignette archive stills. | A | Measured | Greene heavy vignette with the right half or the bottom fading to black; Hart heavy vignette; Tomlinson soft vignette; McConaughey archival stills in white frames with a soft vignette; Zelenskyy archive with vignette | Outside values (C): Lumetri Vignette Amount -0.6, Midpoint 50, Roundness 0, Feather 50 (3v4N @0:08:45); mkpt2 reads Amount about -5 in small text, which is the control's end stop and probably misread. |
| R-LOOK-05 | Leave broadcast and TV clips in their native colour. Treat stock, photos and archive. | B | Measured, three clips (descriptive) | Pearlman TV clips bright and saturated, not matched; Grover broadcast footage normal colour (ABC and ESPN bugs); Adesanya fight highlights normal broadcast contrast; against five clips with treated stock and archive (R-LOOK-06 to R-LOOK-10) | Descriptive. No source states a matching rule for B-roll. |
| R-LOOK-06 | Use black and white or full desaturation as the colour of a beat: an ident, a low point, evidence. Bring colour back on the hopeful line. | A | Measured | Greene B&W face 24.0-26.7 and B&W friends B-roll; Hart B&W plate on "THAT'S HOLDING YOU BACK"; Tomlinson B&W 45.92-49.6 and archive 80.16-81.28, colour at 49.6; McConaughey B&W ident 25.4-26.88, B&W McRaven portrait, last shot desaturating 109.8-111.5; Zelenskyy B&W archive, guest desaturates 111-113; Grover B&W confetti 14.5; Adesanya monochrome cage walk 49.96-51.28 with a slight green tint | Seven of eight; Pearlman has none. Same device as R-GFX-40 and R-TRL-35. |
| R-LOOK-07 | Treat archive as degraded media: soft-edged window, dust and gate marks for old footage, B&W with vignette and a green or yellow tint for documentary evidence, and let it sharpen toward the present. | A | Measured, insider consistent | Hart VHS-like stand-up 40.5-41.7 and 48.7-52.8, archive graded more saturated and warm with film-gate softness, sharp arena wide at 107.72; Zelenskyy archive B&W with vignette and tint, mild grain; DeDV #87 and #92 @1:12:09, @1:15:10 (degraded old footage getting sharper toward the Netflix special) | Hart's archive is also R-GFX-41 and R-GFX-44. |
| R-LOOK-08 | Tint stock footage with one dominant colour per beat to carry the mood. | A | Measured | Tomlinson cold blue for X Factor (39.6, 54.4) and orange-red concert shots 70.5-71.0; Adesanya blue crowd (mid-tones about #3040C0, estimate); Zelenskyy orange night wash 23.7-29.6, warm tint on missile clips, orange and teal on explosions; Hart red wash 43.36 and 64.76; Greene warm sepia or cold teal stock | Hex values are eyeballed from compressed frames.. |
| R-LOOK-09 | Add chromatic aberration or an RGB split to treated stills and glitch transitions. | A | Measured | Greene 4.0 and 81.56 s plus B&W friends B-roll with chromatic offset and a red splat; McConaughey McRaven portrait with red-cyan fringing and photos with a slight chromatic fringe; Grover RGB split 20.9-21.1 into black; Pearlman whip with RGB fringing (R-GFX-41) | |
| R-LOOK-10 | Do not add grain to interview footage. Allow dust, scratches or grain on archive and card textures only. | A | Measured, absence | No visible grain in Greene, Tomlinson, Pearlman, Adesanya, Grover interview shots; McConaughey compression noise only; Hart dust only in the archive gate; Grover grit and scratches on card textures; Zelenskyy mild grain on archive; McConaughey full: film grain on photo cards | 720p and 360p cannot show fine grain, so "not visible" is not "absent in the source". |
| R-LOOK-11 | Use a light leak or lens flare overlay sparingly, about 0.4 s each, one to three per trailer. | A | Measured | Grover 40.56-40.94 s warm orange to magenta-plum, white-out 40.80-40.88, cool cyan edge at 40.92; McConaughey lens flares at 61.88, 78.4, 90.04; McConaughey full: yellow-green leak strip on square photo cards, red leak entry on film-clip cards at 4004-4006 s | Full values in R-GFX-34. Greene, Tomlinson, Hart, Zelenskyy show none. |
| R-LOOK-12 | Letterbox only a Hollywood actor's hook or ident, and never keep it. | A | Measured, insider consistent | McConaughey 2.13:1 (1280x600, 60 px bars) from 0.0, held to 23.48, open by 26.2 s; Hart 2.76:1 only at 35.76-38.4; six openings and the full McConaughey body have none; DeDV #86 @1:11:42 | Prior-art file said 2.39:1; measurement says 2.13:1. Details R-GFX-27 to R-GFX-30; derived bar sizes in Recipe L12.. |
| R-LOOK-13 | Add one small deliberate "fault" per hook or sequence so a shot feels raw: start a shot defocused and pull to sharp, hold a soft blur, or add a virtual pan on the music. | A | Measured, insider (single witness) | DeDV #45 @0:38:40 (perfect imperfection: a focus pull, a blur), #67 @0:55:47 (virtual pan on music); Tomlinson 14.6-18.7 focus-pull reveal of the sister clip, fades up from black; Zelenskyy 96.04 guest shot starts defocused; McConaughey blurred guest shot after the McRaven photo at 93.48-93.6 (hand on chin; a blur dissolve, less clear than the other two) | Insider's reasons: it reads as real; his analogies are sitcom cut-ins and lens dust. No values exist for blur radius or pull length; Tomlinson's reveal runs about 4 s. |
| R-LOOK-14 | Pick the host's reaction cutaways as imperfections: often not from the moment the guest says the line. | B | Insider | DeDV #46 @0:40:00 | Single witness. Placement rules are in `cutting-and-broll.md`. |
| R-LOOK-15 | For a deliberate genre flip, tilt the shot with a zoom plus slight rotation (Dutch angle) and add a small focus pull "as if the camera person wasn't ready". | B | Insider | -IT2 part2 #26 @1:41:32-1:42:42 (Sexton hook) | No degrees, scale or duration are given. Not measured in the eight openings. |
| R-LOOK-16 | When a real shot must sit beside AI-made footage, grade the REAL footage toward the AI plate: lower the lighting and add a little blue. | B | Insider | -IT2 part2 #43 @2:01:43 (AI costume variations of the host) | Direction only, no values. 2026-era. |
| R-LOOK-17 | Animate AI-made footage a little (slow push, motion) so it does not feel "not quite real". | B | Insider | -IT2 part2 #45 @2:04:27-2:04:57 | The stated reason is the insider's own. |
| R-LOOK-18 | Never drop stock in raw: justify it, then work on it. | B | Insider | -IT2 part2 #46 @2:05:03-2:05:23 (AI lets him enhance stock beyond what the team could do by hand) | R-TRL-66. |
| R-LOOK-19 | Use AI B-roll for story scenes that cannot be shot or licensed, such as a chase or a capture for an ex-CIA guest. | B | Insider | -IT2 part2 #44 @2:03:04-2:04:27 (actors, crew and sets "would blow our yearly budget" for 10 seconds); #38 @1:58:06 (AI in every trailer, "a best friend", never to replace the story) | None of the eight openings was checked for AI footage; see gaps. Frames needed: the Bustamante trailer. |
| R-LOOK-20 | Cut AI variations exactly on beats for a gag: one variation per beat, on a light moment. | B | Insider | -IT2 part2 #42 @2:00:42-2:03:04 (five costumes, cut on the beats; people commented and laughed) | Single trailer, not seen. |
| R-LOOK-21 | Make low-quality AI material look chosen: add a pixel or TV-static texture, then ramp the texture in only after the new picture is fully visible. | C | Outside rebuild | mkpt1 @0:24:03-0:24:23; mkpt2 @0:25:00 (opacity 0 to 100 a couple of frames in); Recipe T12 | His own robot effect. R-GFX-55. |
| R-TOOL-01 | The DOAC trailer toolset named by the insider: Premiere Pro, After Effects, Photoshop (Adobe Creative Cloud), ElevenLabs, Musicbed, Artlist, Notes on iPad, Pages, Google Docs. | B | Insider | -IT2 part2 #62 @2:33:20-2:33:50 ("the magic" is made in Adobe CC); 4xBk c10.7 @0:48:49-0:49:09 (Premiere and After Effects only) | What ElevenLabs is used for is not stated (voice-over is implied, tier C). Plug-ins and presets are not named by him. |
| R-TOOL-02 | Build the Premiere foundation sequence dialogue first, then add music, sound design, B-roll and text, then make the other aspect-ratio versions ("ratios"). | B | Insider | 4xBk c10.7 @0:48:49-0:49:09 (layers added: music, B-roll, text, ratios); c10.9 @0:49:29 (sound design pass); RRgI @0:06:42-0:07:43 | "Ratios" is never defined (aspect versions inferred). Same order as R-SND-24. |
| R-TOOL-03 | Use AI in some element of every trailer (intro cards, voice-overs, B-roll, enhanced stock), as a tool and never in place of the story. | B | Insider (2026 era) | -IT2 part2 #38 @1:58:06; DeDV #100 @1:22:44 | Names no tool except ElevenLabs. 4xBk (2024-09) does not mention AI. |
| R-TOOL-04 | Do not give an AI the transcript to write the trailer or pick the hook. | B | Insider | DeDV #101 @1:23:01 (tests failed: it misses detail and the bridge between topics); -IT2 part2 #40 @1:59:47 (he types the intro lines himself) | Conflicts with mkpt1 @0:06:41-0:09:23 (Claude Opus 4.5 proposes a structure from DOAC transcripts), which he makes safe by watching the full episode, colour-labelling clips and verifying. Prefer the insider. |
| R-TOOL-05 | Read the whole transcript first and mark selects there; use the editor's transcript panel to export text. | B | Insider, outside consistent | RRgI @0:06:42; 4xBk c10 @0:45:00-0:48:28 (iPad highlights, notes page, typed order); 4tpm @0:07:58 (Text panel transcript); mkpt1 @0:06:41 (export to a text file) | Recipe P1 and T15. |
| R-TOOL-06 | Use AutoCut only on the hook and trailer for jump-cuts. Keep natural pauses in the body. | C | Outside tool, measurement agrees | 3v4N @0:00:20-0:00:46 (silences removed first; 350 ms values, possibly a preset); full McConaughey body 509 spans of at least 1 s below -45 dB; 0 spans in the trailer, host intro and reads; Clips files keep breaths | AutoCut is plugged by Oskar (partly commercial). The DOAC method for jump-cuts is unknown. |
| R-TOOL-07 | Make caption text an animatable graphic, not a subtitle track: in Premiere use Upgrade Caption to Graphics. | C | Outside rebuild | 4tpm @0:08:39-0:08:59 (subtitles cannot be animated) | DOAC captions pop in at 0-1 frame (R-CAP-33), so the build only supplies the look. |
| R-TOOL-08 | Copy one drop-shadow effect to every text layer with Paste Attributes; do not set a different shadow per layer. | C | Outside rebuild, DOAC consistent | 3v4N @0:03:49 (black, 93%, 123 degrees, 11, 18); DOAC soft dark shadow, no outline (R-CAP-30) | Values are Oskar's. |
| R-TOOL-09 | Blur a word in over 4-12 frames; Gaussian Blur Blurriness 47 to 0 over 5-10 frames (3v4N) or 20 to 0 over "a couple of frames" with Easy Ease (4tpm). | C | Outside values, DOAC timing measured | DOAC resolve 4-12 frames (R-CAP-35); 3v4N @0:04:19 (Repeat Edge Pixels on); 4tpm @0:09:00-0:09:39 (Edge Behaviour Repeat Edge) | 4tpm's "couple of frames" is shorter than DOAC's emphasis resolve. |
| R-TOOL-10 | Put a roto-brushed speaker in front of a graphic with a track order (speaker above the graphic) and four stacked drop shadows. | C | Outside rebuild | 3v4N @0:07:04-0:08:45 (Recipe T7) | The original DOAC calendar-grid beat was not measured. |
| R-TOOL-11 | Fake a second camera with a "ZOOM" adjustment layer: Transform, keyframed Position and Scale, moving to one side and back. | C | Outside rebuild | mkpt2 @0:35:40-0:36:40 (frame A4-2160: Position 1920,927 (?), Scale about 140 (?)); 3v4N Recipe B (duplicates the A-roll to simulate 3 cameras, demo only) | He had one iPhone angle. DOAC has jump-cut punch-ins inside one shot (McConaughey 8.0, 9.0 s) and an insider virtual pan (R-LOOK-13), so the device fits, the values do not come from DOAC. |
| R-TOOL-12 | Use Mister Horse Animation Composer (formerly Premiere Composer) transitions only at emphasis points, never on every cut. | C | Outside | 4tpm @0:13:02-0:13:22; mkpt2 @0:44:03 (Ease Fade Separately 3, In) | R-GFX-52. |
| R-TOOL-13 | Keep a background still under any clip scaled below 100% so no black void shows. | C | Outside rebuild | 3v4N @0:02:28 (Photoshop-generated background, Scale key 102.0) | |
| R-TOOL-14 | Ask an LLM for After Effects expressions in plain English rather than hand-writing them. | C | Outside claim | mkpt2 @0:25:40-0:26:00; @0:47:42-0:48:02 (colour-cycling outline; he sells AI courses) | Hype caveat. Recipe T20. |
| R-TOOL-15 | For the Resolve marker workflow: keep the original timeline untouched; duplicate it; stack the timelines; pull the marked pieces up. | C | Outside, own rules | OZv9 @0:57:05-1:02:39 (Recipe T22) | Audio-only source (no video); he did not work on DOAC (CORRECTIONS.md). |

## Recipes

Labels: **DOAC method** = described by the insider, process-level, no values. **Derived** = built from DOAC measurement, method unknown. **Outside rebuild** = another editor's own build, values are theirs. Every value below is as read from frames or speech; "(?)" marks a doubtful read.

### DOAC method (process-level; insider, single witness)

**P1. Story-first selects (4xBk c10 @0:41:47-0:50:00; RRgI @0:06:42-0:07:43; -IT2 part2 #10, #12 @1:26:52-1:27:12).**
1. Receive the finished recording (2 to 2.5 h) and the research sheet; read the whole transcript (iPad highlights, a notes page, a document where chosen lines are typed in order).
2. Old way: copy every good moment to a second sequence and listen; newer: a teammate cuts the pod to about 1 hour of soundbites without a story (4xBk @0:45:40).
3. Pick the template (problem-cost-solution; risk-repercussions-what can you do; bottom-to-top journey) and decide the emotional target per guest.
4. Build the dialogue foundation in Premiere and cut to about 90 s; then music, sound design, B-roll, text, ratios; review chain; release; start the next trailer next day (about 2.5 days per trailer).

**P2. Genre-first brief (-IT2 part2 #22-#23 @1:38:21-1:40:21).** Name a genre or two; list the codes (fonts, B-roll, music); have the text assistant collect posters and stills of that genre and reproduce the text style (analog password block reveal for a spy look; redaction bars for an exposé look).

**P3. AI intro card (-IT2 part2 #39-#41 @1:59:07-2:00:37).** About 10 s. Type the exact lines; run several AI voices; stitch the most natural bits; never one voice.

**P4. AI costume gag with a grade match (-IT2 part2 #42-#43 @2:00:42-2:03:04).** Choose a light, beat-driven moment; generate costume variations of the host's shot (five); lower the lighting and add a little blue to the real footage; cut exactly on the beats, one costume per beat.

**P5. AI B-roll and stock (-IT2 part2 #44-#47 @2:03:04-2:06:47).** Generate Hollywood-style scene footage where a shoot is out of budget; add some animation; justify every stock clip and enhance it; the crash zoom on the host's eye in the Jacobsen trailer was done by hand over hours.

**P6. Monetisation check (DeDV #58 @0:50:00-0:50:13).** Blur risky props; upload to a private link first to see whether YouTube flags it.

### Outside rebuilds in Premiere Pro (exact values)

**T1. Per-word caption stack (3v4N @0:02:48-0:06:43; sequence 1920x1080, 29.97 fps).**
1. Screenshot the reference text; Adobe Fonts Visual Search gave Neulis Sans (ASR "Neale Sans"); install via Adobe Fonts.
2. Type the first word; Essential Graphics: Neulis Sans Bold or Extra Bold, fill white #FFFFFF, stroke off, background off, Essential Graphics shadow off.
3. Duplicate the layer for each word and retype (V10 down to V7 for STOP, TAKING, LIFE, SO SERIOUSLY). Stress word Extra Bold and larger; connecting words Medium, Semi Bold or Italic. Vector Motion Scale seen 70.9, 72.0, 73.7, 76.7; Source Text sizes 196 and 161; positions e.g. 825.5/625.3, 744.9/546.7, 1198.3/150.5, 966.4/740.3, 924.9/1165.2.
4. Colour the accent word with the eyedropper (his pixels: about #EF4E6E pink-red, #F52B5B, green #1FFF4E; samples of JPEG frames, tier C).
5. Effects, Drop Shadow on one layer: colour black, opacity 93%, direction 123 degrees, distance 11, softness 18. Copy, select the other text layers, Paste Attributes.
6. Effects, Gaussian Blur: Blurriness 47.0 at the first frame to 0 five to ten frames later; Horizontal and Vertical; Repeat Edge Pixels on. Copy to every layer.
7. Stagger start times so each word enters on the spoken word and all end together. Stepwise reveal inside one layer: Crop effect or keyframed Source Text.
8. One hero word in Lora Bold (the serif; ASR "Liberation"). Use the reference screenshot at partial opacity as a tracing guide, then delete it.

**T2. Create captions from the transcript (4tpm @0:07:58-0:09:19).**
1. Select the "Trailer Base" sequence; Window, Text, Transcript; transcribe; click the CC icon, Create captions.
2. Dialog: Caption preset Subtitle Default; Format Subtitle; Stream None; Style None; Layout Single Line; Maximum length 20 characters (default 42); Minimum duration 3.0 s (left at default); Gap between captions 0 frames; Remove Punctuation ticked on screen (her speech says untick, screen wins).
3. Select all caption clips; Graphics and Titles, Upgrade Caption to Graphics.
4. Restyle in Essential Graphics (hers: red italic heavy condensed keyword, small white italic).

**T3. Blur-in (4tpm @0:09:00-0:09:39).** Effects, Video Effects, Blur and Sharpen, Gaussian Blur on the text layer; at the clip start click the Amount stopwatch, Amount about 20; a couple of frames later Amount 0 (Uniform Blur ticked, Edge Behaviour Repeat Edge); select both keys, right-click, Easy Ease. For the 3v4N values see T1 step 6.

**T4. Highlighter swipe (4tpm @0:09:39-0:10:40).** Not a DOAC device (R-CAP-32 only matches a red slab).
1. Project panel, right-click, New Item, Color Matte, yellow. Place it on the track directly above the text.
2. Effect Controls, Opacity, Blend Mode Multiply (it only shows on light backgrounds).
3. Motion: untick Uniform Scale; her example Scale Height 26.6, Scale Width 77.5, Position 1891.5 / 1207.5, anchor 1920 / 1080 (so the sequence is probably 3840x2160 (?)).
4. Crop, stopwatch on Crop Right: first key 100, a couple of frames later 0.

**T5. Opening pop (3v4N @0:02:07-0:02:48).**
1. Project, New Item, Adjustment Layer, over V1 for about 1 s 15 f (nested sequence 00:00:01:15).
2. Effects, Transform on the adjustment layer; Scale key 74.0 at frame 0 to 100.0 about 1 s later; two keys only; right-click both, Bezier; open the velocity graph (velocity 129.9/s seen); Shutter Angle 360 on.
3. Put a Photoshop-generated background still on V3 (Scale key 102.0) and nest the pop on V4 so no black frame shows.
4. Drop the clap SFX at frame 0 and a piano note a little later (sound levels in `sound-and-music.md`, Recipe S6).

**T6. 1-2-3 slide-up counter (3v4N @0:05:00-0:05:55).** Three text layers "1", "2", "3" in Neulis Sans Extra Bold; Transform effect (saved preset "oel transform"): Position Y 567.7 to 540 over a few frames, x 960, Bezier, Shutter Angle 120 then 360; three camera-shutter SFX, staggered, one per digit.

**T7. AI grid behind a roto-brushed speaker (3v4N @0:07:04-0:08:45).**
1. Screenshot the original calendar. Hera, Image Reference, upload; prompt (paraphrased): a bigger grid with more cells outside the view, green highlight not visible at first, then highlight Christmas Eve, Christmas Day, Boxing Day and New Year's Day; follow-up: scroll and zoom out a little.
2. Hera export dialog: Resolution 4K (360p, 720p, 1080p, 4K); Transparent background Yes; Format MOV (MP4, GIF, WebM); Frame rate 60 (24, 25, 30, 60). The dialog's defaults before he changed them were 1080p, No, MP4, 30.
3. Premiere to After Effects by Dynamic Link (comp "project file Linked Comp 01"): Roto Brush and Refine Edge, version 3.0, Feather 5.0, Contrast 80%, Shift Edge 0%, Reduce Chatter 0%. Render back.
4. Premiere: speaker on V6 above the grid; grid file `..4k_prores_60_16-9` on V4, Scale 57, Position 1185.4 / 632.3, Luma Key; nest.
5. Stack four Drop Shadows ("oel shadow" preset): black, opacity 100, direction 0, distance 20, softness 1547 (may be 154.7; the field reads 1547,0).
6. Cutaway for the beat: hand, arm and mug from elsewhere, zoomed on an adjustment layer so the mouth does not show; Gaussian Blur on that layer.
7. Adjustment layer above: Transform Scale peak 115.6 with Position keys and Bezier (bell-shaped velocity); Gaussian Blur; Lumetri Color Vignette Amount -0.6, Midpoint 50.0, Roundness 0.0, Feather 50.0.
8. Sequence, Render In to Out, play.

**T8. Punch-in on one emphatic word (3v4N @0:06:23-0:06:35).** Adjustment layer on a higher track; Transform Scale keys (one key 100.1, velocity 5.1/s, Bezier); the word "F**KING" in the accent colour, asterisked.

**T9. AutoCut Silences and Podcast multicam (3v4N @0:00:20-0:01:30).**
1. AutoCut (Window, Extensions or UXP Plugins), Silences: Entire timeline, In/Out points or Selected clips; tick audio tracks A1-A8; Validate sections (red button).
2. Preset Calm, Measured, Paced, Energetic or Jumpy, or type values: remove silences longer than 350 ms, keep talks longer than 350 ms, padding before 350 ms, after 350 ms (all four read 350, possibly a preset default). Cut and Delete Silences.
3. Add J and L cuts by hand in the intro so no shot sits in silence.
4. Multicam demo (A-roll duplicated to simulate three cameras): AutoCut, Podcast, Entire timeline, Validate; Speakers, Add Speaker (audio track plus name, priority); Cameras, Add Camera (video track plus visible speakers); Reaction Shots on (it shows a wide or the non-speaker now and then; off means no maximum shot length); Start Podcast Editing, Disable Unused Clips.

**T10. Vignette and Lumetri preset (3v4N @0:01:46-0:01:55, @0:08:45).** A saved Lumetri preset ("oel lumetri", settings not shown) dragged on the footage; vignette as in T7 step 7.

**T11. Premiere transcript-first workflow (4tpm, mkpt1; outside).**
1. Text panel, Transcript tab; transcribe the sequence (4tpm @0:07:58; her speaker shows "Unknown").
2. Export for an LLM: three-dot menu, Export, Export to text file (mkpt1 @0:06:41-0:09:23).
3. Her sequence layout: Main Comp (multicam), Soundbites (3-10 s clips, 4-5 min from a 1 h 40 episode), Trailer Base, Trailer, Trailer Broll; up to about 12 video and 9 audio tracks; dialogue on A1-A3; a pink top clip named for a 2.76 PNG (probably a cinema-bar overlay (?)).
4. Intro structure with an LLM (mkpt1): paste DOAC intro transcripts and the episode transcript into Claude Opus 4.5; ask for the structure and clips that recreate it; watch the full episode, colour-label good clips, paste them at the end, export that selection's transcript and re-ask only for framing; verify by watching. The insider's warning against this is R-TOOL-04.

### Outside rebuilds in After Effects and AI (exact values, mkpt1 and mkpt2; comp "Robot intro rec" 3840x2160, 29.97 fps, 0;00;13;11)

**T12. Robot transition and TV-static degrade (mkpt1 @0:16:22-0:25:00; mkpt2 @0:25:00-0:26:20).**
1. Style swap: Export Frame at the first frame of the section; Google AI Studio, Playground, Nano Banana Pro (gemini-3-pro-image-preview; he prefers it for chosen aspect and resolution and no watermark); upload; prompt: front view, same composition, "Photorealistic, high quality, 8K, cinematic lighting, sci-fi style"; Aspect 16:9, Resolution 1K, Temperature 1; Run.
2. Render the section; Higgsfield, Video, Edit Video: reference video plus the AI image plus the prompt; model Kling Motion Control, orientation Video, quality 1080 (720 offered); download; in Premiere right-click both clips, Replace With After Effects Composition.
3. Both clips start and end on the same frame (drop the top layer's opacity to align, then restore). On the AI layer add CC Radial ScaleWipe, Completion 100% to 0% over about 6 frames (background only).
4. Runway ML, Remove Background: drop the clip, click the subject, Include and Exclude to fix the mask (he keeps the coffee cup), Done Masking, Export; do the same for the robot. In AE add Keylight 1.2 to both; label layers (orange real, blue robot); start the robot a few frames behind.
5. Duplicate the robot layer, Pre-compose; inside add Card Wipe, Transition Width 100, Transition Completion 50%; disable the bottom layer inside; in the main comp move the 50% key a few frames later and set 100%.
6. Layer, New, Null Object; pick-whip all layers to it; select it, P then Shift+S; two keys on Position and Scale about 10 frames apart; Scale about 130%; Keyframe Assistant, Easy Ease.
7. New adjustment layer: Mosaic 533 x 520 blocks (spoken 530 x 520), Sharp Colors on; Grid, Size From Width and Height Sliders, Width 4.0, Height 5.0, Border 1.0, Opacity 100%, Blending Mode Hard Light, Invert off; CC Lens, Center 1920,1080, Size 500 to 143 to 191 (about 10 and 13 frames apart), Convergence 100. Layer opacity 0% at its first frame to 100% a couple of frames later.
8. Last adjustment layer: Brightness and Contrast, Option-click the Brightness stopwatch, expression `wiggle(8, 5)` (base Brightness about -4 (?)).

**T13. Second AI shot (mkpt2 @0:26:40-0:28:42).** First frame of the robot clip into Nano Banana Pro (Aspect Auto, Resolution 1K, Temperature 1), prompt "act as if you are pressing a transparent floating download button"; then Higgsfield, Create Video, Google Veo 3.1, Frames mode with a start frame, scene prompt (front view, straight-on camera, robot on a futuristic metallic couch, photorealistic, 8K, cinematic lighting, sci-fi), Quality 1080p, 16:9, 4 s, Generate (58 credits), Multi-shot mode off; copy the earlier adjustment layers onto the new clip and nudge position and rotation.

**T14. Comic cutout with an arrow pop (mkpt2 @0:29:02-0:30:20).** Nano Banana Pro prompt of comic-book keywords (halftone dots, bold ink outlines, cel shading, pop-art, warm orange-yellow backlight, vintage print, crosshatch, 1980s graphic novel) plus "video editor" bottom-left in a comic font, Resolution 1K, Aspect Auto; hard cut with a sound effect; arrow image: Position, Scale, Rotation keys, copy the start values a few frames later so it pops from the bottom-left, Opacity 0 to 100, select all keys, F9 (Easy Ease), graph editor fast start, slow end.

**T15. Hand-drawn highlight loop (mkpt2 @0:30:40-0:31:48).** Pen tool, rough rotated ellipse, no fill, yellow stroke width about 8; Deep Glow 2 (Glow Mode Exponential, Blend Mode Screen, Exposure 0.10, Radius 100 in the frame, spoken 200); Roughen Edges (Edge Type Roughen, Border 5.90, Edge Sharpness 1.00, Fractal Influence 1.00, Scale 225, Stretch 0, Complexity 10, Evolution 0); Add, Trim Paths, End 0 to 100, Easy Ease, reshape in the graph editor (steep S curve).

**T16. Paper-rip reveal (mkpt2 @0:31:40-0:33:05).** Green-screen paper pack: trim to where the rip starts and ends, split at the end; pre-compose the comic and its background; Keylight on the pack with the green maxed; duplicate the comic layer and add a second Keylight for the blue panel so the portfolio shows through; scale the portfolio in on the stat during the rip (Easy Ease, graph editor). Fix seasonal decoration in a proof screenshot first.

**T17. Whiteboard spotlight (mkpt2 @0:34:41-0:35:55).** Adjustment layer plus Lumetri Color; pen-tool shape around the board; Mask Inverted; Exposure -1.7 while styling; Mask Expansion 30 px; Mask Feather large (about 220 px (?)); keyframe Mask Path to follow the board; Exposure keys 0, -2.5, 0.

**T18. Polaroid pop-ups (mkpt2 @0:33:41-0:37:22).** Photo-frame PNG with each photo masked into it, pre-compose each pair (three); Runway Remove Background on the person and couch, Keylight, place above so photos rise from behind the couch; keyframe Scale and Position with rotation and size variety, staggered, then paste the keys reversed for the exit.

**T19. Full-screen word-by-word caption (mkpt2 @0:37:22-0:39:20).** Adjustment layer with Lumetri Exposure keyed down to dim the picture; Cmd/Ctrl+T per word, Montserrat Black, all caps, white #FFFFFF, no stroke; scale lines 1-3 to about 136% and the last word to about 270% so every line ends on the same right edge (block about 92% of frame width and 89% of height); one word blue (about #1B9BF0, eyeballed); stagger layer starts by ear; optional Animation Composer text "In" preset with Stagger Ascending. Text on a path: Text layer, Path Options, Path = Mask 1.

**T20. Thought-bubble with orbiting camera (mkpt2 @0:40:20-0:48:02).**
1. Paper grid background plus four icon PNGs; pen-tool bubble (a Flaticon bubble only as a tracing guide); track-matte the paper to a filled copy; blue outline (about #2D8CE8, eyeballed).
2. Hand Drawn Effect preset (Effects and Presets, search "draw", Animation Presets, Image - Creative): Overall Displacement 8.00, Rough Edges 30.00, Effect Speed 8.00, Wiggle Amount 1500.00, Low Frequency Amount 8.0 Size 50.0 Complexity 2.0, High Frequency Amount 30.0 Size 5.0 Complexity 5.0 (preset defaults, some digits unclear).
3. Stars stock video behind (a subscription stock library; the transcript's "stairs" is an error for "stars"). Text on a path: Montserrat Medium, about 254 px, white caps.
4. Deep Glow on text and stroke, low exposure and high radius: bubble layer Exponential, Screen, Radius 264.00, Exposure 0.30 (spoken about 150). Icon drop shadow: black, 100%, direction 135 degrees, distance 9.0, softness 26.0.
5. Animation Composer: preset Ease Fade Separately 3, click In (Shift Transition, Opacity 0%, Reversed Order off).
6. Four surrounding bubbles: copy the pre-comp, 3D layer switch on, push far to the side, tint red, green, purple, orange; dark solid with an inverted, feathered ellipse mask as a vignette; Effects adjustment layer with CC Lens, Brightness and Contrast with the wiggle expression, and a Gaussian Blur masked to keep the centre sharp.
7. 3D camera: keyframe Position, Point of Interest and rotations; Zoom 5333.3 px (the 50 mm preset in a 3840 comp, inference), Blur Level 100%, Iris Shape Fast Rectangle; one long zoom out at the end; the graph editor sets each move's speed to the voice.
8. Colour-cycling outline: open the bubble pre-comp, Effects, Fill colour, Option-click the stopwatch, paste an expression written by Claude: `b = sin(freq * time * PI * 2 + 4.188) * 0.5 + 0.5`, returning `[r, g, b, 1]` (the r and g lines are off-screen; 4.188 is two thirds of 2 PI, so a 120 degree offset per channel is probable).

**T21. Mister Horse transitions (4tpm @0:13:02-0:13:22).** Install Animation Composer (screen banner; the spoken name was Premiere Composer); open the Transitions folder; drag a preset onto a cut at an emphasis point only; her two uses were a zoom-out transition after the B-roll setup and a whip pan on a host question.

**T22. Resolve marker workflow for story selection (OZv9 @0:57:05-1:02:39; audio only, no clicks or shortcuts named).**
1. New timeline; drop in the full podcast; keep it in the "timeline" folder.
2. Play the whole thing without editing; place a marker on each moment that might serve: green = definitely use (statements and answers), orange = maybe (colour name garbled, "something like orange"), red = questions; also mark funny parts and the slot for a pattern interrupt.
3. Do not touch this timeline. Duplicate it; use stacked timelines; pull the green moments from the bottom (original) timeline up into the top one; the markers stay on the original.
4. Build the trailer on the top timeline.

**T23. Music-library search inside Premiere (mkpt1 @0:10:22-0:11:24).** Panel, Music tab; mood Suspense; one track, three-dot menu, Find similar; Import to timeline at playhead; full steps in `sound-and-music.md` Recipe S3.

**T24. "ZOOM" adjustment layer as a virtual camera and fake multicam (mkpt2 @0:35:40-0:36:40; 3v4N @0:00:46-0:01:30).**
1. New adjustment layer named ZOOM with the Transform effect (he says the layer itself or a null also works).
2. Keyframe Position and Scale: two keys each; frame reads Position 1920, 927 (?) and Scale about 140 (?); zoom toward the right edge, then move left to make the shot feel busier.
3. He needed this because he had one iPhone angle; he says DOAC often has several (hearsay).
4. Multicam by plug-in instead: 3v4N duplicated the A-roll to simulate three cameras and ran AutoCut Podcast (T9 step 4).
5. DOAC evidence: jump-cut punch-ins inside one shot (McConaughey 8.0 and 9.0 s) and the insider's virtual pan timed to the music (R-LOOK-13); no DOAC scale values exist.

**T25. Drop shadow value sets in one place (all outside).** Text: black, opacity 93%, direction 123 degrees, distance 11, softness 18, copied with Paste Attributes (3v4N, T1). Nested grid: black, 100%, direction 0, distance 20, softness 1547 (maybe 154.7), stacked four times (3v4N, T7). Icons in an AE bubble: black, 100%, direction 135 degrees, distance 9.0, softness 26.0, Shadow Only off (mkpt2, T20). DOAC measurement: a soft dark shadow of about 3-4 px, offset down-right, no outline (R-CAP-30).

**L12. Letterbox bars (derived from DOAC measurement; method unknown).** McConaughey: 60 px bars on 720p, 8.33% of the height each (90 px at 1080p, 180 px at 2160p), animating from 0 to full in 1.32 s, held to 23.48 s, opened over 23.48-26.2 s (no return). Hart ident: 2.76:1 window, 1280x464 at 720p, bars 128 px each (17.8%) at 35.76-38.4 s. 4tpm's timeline carries a PNG named for a 2.76 frame on the top video track, probably the same kind of overlay (?).

## Plugins and tools named across the sources

| tool | used for | used by | source and tier of the claim |
|---|---|---|---|
| Premiere Pro | the trailer build, captions, mixing, transcripts | DOAC (insider); all outside editors | -IT2 #62; 4xBk c10.7 (B) |
| After Effects | B-roll animation and VFX, roto, transitions | DOAC (a teammate, insider); mkpt, 3v4N | 4xBk c10.7; -IT2 #62 (B); mkpt, 3v4N values (C) |
| Photoshop | generated stills, backgrounds | DOAC (named); 3v4N background still | -IT2 #62 (B); 3v4N @0:02:28 (C) |
| DaVinci Resolve | marker-based story selection | OZv9 teacher (not DOAC) | OZv9 @0:57:05 (C) |
| ElevenLabs | AI voice-over for intro lines | DOAC (named, use implied); mkpt1 | -IT2 #62 (B); mkpt1 @0:14:22 (C) |
| Musicbed, Artlist | licensed music | DOAC (named by the insider) | -IT2 #62 (B) |
| A subscription music library (Premiere panel) | mood and genre search, Find similar, Search by video | mkpt1; 4tpm; OZv9 | mkpt1 @0:10:22 (C) |
| A subscription stock-and-music library | music, SFX, stock video (stars) | 4tpm ("personal favourite"); mkpt2 | 4tpm @0:06:37 (C) |
| freesound.org, YouTube audio library, Pixabay | SFX | 4tpm; 3v4N (clap, piano note) | 4tpm @0:14:30; 3v4N @0:02:28 (C) |
| Notes on iPad, Pages, Google Docs, Word | reading the transcript, writing the script and intro lines | DOAC (insider); Word in 4xBk | -IT2 #62; 4xBk c10.2 (B) |
| Adobe Podcast, Enhance Speech | voice clean-up | Oskar (3v4N) | 3v4N @0:01:35 (C) |
| AutoCut (Silences, Podcast) | silence jump-cuts, multicam | Oskar (3v4N) | 3v4N @0:00:20 (C; plugged) |
| Hera | AI motion graphic (calendar grid) with transparent export | Oskar | 3v4N @0:07:04 (C) |
| Roto Brush 3.0 | speaker cut-out in After Effects | Oskar | 3v4N @0:07:44 (C) |
| Runway ML, Remove Background | green-screen cut-out of a person | mkpt1, mkpt2 | mkpt1 @0:20:00 (C) |
| Keylight 1.2 | key out the green | mkpt1, mkpt2 | mkpt1 @0:20:00 (C) |
| Nano Banana Pro (Google AI Studio) | restyle a frame, comic image | mkpt1, mkpt2 | mkpt1 @0:16:22 (C) |
| Higgsfield with Kling Motion Control or Google Veo 3.1 | AI video from a frame | mkpt1, mkpt2 | mkpt1 @0:18:15; mkpt2 @0:26:40 (C) |
| Claude (Opus 4.5) | intro structure, intro script, After Effects expressions | mkpt1, mkpt2 | mkpt1 @0:07:22 (C); the DOAC insider advises against AI scripting (B) |
| ChatGPT | OZv9 slide text; mkpt1 calls it "robotic" for copy | OZv9, mkpt1 | OZv9 @0:05:42 (C) |
| SuperWhisper | dictation of prompts | mkpt1 | mkpt1 @0:07:22 (C) |
| Deep Glow 2, Roughen Edges, Trim Paths, CC Lens, CC Radial ScaleWipe, Card Wipe, Mosaic, Grid, Brightness and Contrast | effects named in the AE builds | mkpt1, mkpt2 | values in T12-T20 (C) |
| Mister Horse Animation Composer (Premiere Composer) | transitions, text-in presets | 4tpm; mkpt2 | 4tpm @0:13:02 (C) |
| Adobe Fonts Visual Search | identify a font from a screenshot | Oskar | 3v4N @0:02:48 (C) |
| Lumetri Color | vignette, exposure, spotlight | Oskar, mkpt2 | 3v4N @0:08:45; mkpt2 @0:34:41 (C) |
| Premiere generative extend | hold a shot and stretch music | DOAC (insider) | DeDV #62 @0:52:56 (B; transcript garbled) |

## Decision tables

Look by beat

| beat | picture treatment | rules |
|---|---|---|
| Guest on camera | low-key, warm skin, cool wall, vignette | R-LOOK-01, R-LOOK-04 |
| Ident or name card | B&W or heavy flash, letterbox for an actor | R-LOOK-06, R-LOOK-12 |
| Low point | B&W or desaturate; colour returns on the hopeful line | R-LOOK-06 |
| Old footage, memory | soft window, dust, gate; sharpen toward the present | R-LOOK-07 |
| Evidence under a fact | B&W, vignette, tint; subtitle | R-LOOK-07, R-LOOK-08 |
| Bridge from story to proof | one 0.4 s light leak | R-LOOK-11 |
| Host to camera after the black | darker, warmer than the interview | R-LOOK-03 |
| Genre flip | Dutch angle plus focus pull | R-LOOK-15 |

Treatment by footage type

| footage | do | do not |
|---|---|---|
| interview | grade per set, vignette, no grain | one LUT for every episode |
| broadcast or TV clip | native colour | match to the interview |
| stock | tint to the mood, work on it | drop in raw |
| archive photo | white print frame, vignette, soft blur-in | leave it flat |
| AI footage | animate a little; pull the real footage toward it | leave it static or mismatched |

Method by effect

| effect wanted | DOAC method | outside rebuild |
|---|---|---|
| word-by-word captions | not described (pop at 0-1 frame, measured) | T1, T2, T19 |
| blur-in | not described (4-12 frames measured) | T3, R-TOOL-09 |
| fake second camera | virtual pan on music (insider) | T24, T9 step 4, R-TOOL-11 |
| AI transition | not described | T12-T14 |
| music search | genre first, 50-60 tracks | T23 |
| story selection | read full transcript, templates | T11, T22 |

## Do not

- Do not apply one LUT to every episode (R-LOOK-02).
- Do not add film grain to the interview (R-LOOK-10).
- Do not colour-match broadcast clips to the interview (R-LOOK-05).
- Do not drop raw stock footage in (R-LOOK-18; -IT2 #46).
- Do not let AI-made footage sit static next to real footage (R-LOOK-16, R-LOOK-17).
- Do not hand an AI the transcript to write the trailer or choose the hook (R-TOOL-04).
- Do not put a static or degrade layer over the start of a transition (R-LOOK-21).
- Do not use a transition on every cut (4tpm @0:13:02; R-TOOL-12).
- Do not draw highlight loops as perfect ellipses (mkpt2 @0:30:40; outside).
- Do not leave a black void behind a scaled-down clip (R-TOOL-13).
- Do not cite any value in T1-T23 as DOAC's own.

## Open questions and gaps

- DOAC's real grade: needs the source files or a 4K download plus a waveform and vectorscope; today only 720p stills judge it.
- Whether any of the eight openings carries AI footage; the insider says AI is in "every trailer". Needs the named trailers (Bustamante, the chronotype gag, the Oz and Sexton hooks) and a frame-by-frame look.
- The values of "perfect imperfection": blur size, focus-pull time, Dutch-angle degrees, virtual-pan travel; none given or measured beyond Tomlinson's roughly 4 s reveal.
- DOAC's actual plug-ins (Animation Composer, Deep Glow and the like) are unconfirmed; the insider names only Adobe CC, ElevenLabs and music libraries.
- Whether the rebuilt "1-2-3" counter and the AI calendar grid exist in the original DOAC clip is Oskar's claim; the original was not measured separately.
- 3v4N's own sheet notes that the original DOAC clip file is 29.97 fps while the measured openings are 25 fps (24 for Zelenskyy); the native frame rate of current DOAC trailers is unknown.
- The Hand Drawn Effect, CC Lens size and Card Wipe values are the presenter's choices; two readings disagree (Deep Glow Radius 100 or 200; Vignette Amount -0.6 or -5).
- A second full episode would show whether the host-intro darker grade and the single-grade body are series rules.

## Reference frames (look these up yourself)

Public video ids and times of the real DOAC frames behind the rules above. No images ship with this repository: open the video at the time shown.

| source (episode-videoid) | time | what it shows | rules |
|---|---|---|---|
| mcconaughey-QMzxNfX-uAg | 0.30 s | 2.13:1 letterbox, low-key warm set, serif caption | R-LOOK-01, R-LOOK-12 |
| mcconaughey-QMzxNfX-uAg | 25.6 s | B&W ident with bars opening | R-LOOK-06, R-LOOK-12 |
| mcconaughey-QMzxNfX-uAg | 111.0 s | last guest shot desaturating | R-LOOK-06 |
| mcconaughey-QMzxNfX-uAg | 90.3 s | B&W portrait with red-cyan fringing | R-LOOK-09 |
| mcconaughey-QMzxNfX-uAg | 61.95 s | lens flare and black dip | R-LOOK-11 |
| hart-5sCGZAcXKWg | 6.7, 6.9, 50.1, 66.0 s | sliced frames, VHS glitch, red-tint archive | R-LOOK-07, R-LOOK-08 |
| tomlinson-lylGyddTiGg | 14.7-18.7 s | fade up from black, defocus to sharp, split screen | R-LOOK-13 |
| tomlinson-lylGyddTiGg | 21.3, 28.0, 31.4, 96.5 s | white-out card, aerial, photo wall, falling silhouette | R-LOOK-04, R-LOOK-08 |
| zelenskyy-5x9dkYIRb58 | 13.8 s | black-void set, side-lit guest | R-LOOK-01 |
| zelenskyy-5x9dkYIRb58 | 38.5 s | B&W satellite archive with vignette and amber subtitle | R-LOOK-07 |
| grover-PjSFlFqxyGc | 40.50-40.94 s | the 0.4 s light leak, frame by frame | R-LOOK-11 |
| adesanya-br5jH40svQ4 | 9.4-12.15 s | blue-cast crowd, low-key entrance, shrunk window | R-LOOK-08 |
| greene-yrwSOMFZvHY | 44, 51, 84, 98 s | vignetted interview and treated B-roll | R-LOOK-04, R-LOOK-06 |
| full-mcconaughey | 143 s | host solo intro, dark warm look | R-LOOK-03 |
| full-mcconaughey | 190 s | standard interview host look | R-LOOK-03 |
| full | rebuild 0:02:20 | Transform pop keyframes on an adjustment layer | Recipe T5 |
| full | rebuild 0:03:50 | Drop Shadow values 93%, 123, 11, 18 | R-TOOL-08, Recipe T1 |
| full | rebuild 0:08:45 | Lumetri vignette -0.6, 50, 0, 50 | R-LOOK-04 |
| full | 0:08:28 | Create captions dialog values | Recipe T2 |
| full | 0:25:00 | After Effects static layer, Mosaic, Grid, CC Lens | Recipe T12, R-LOOK-21 |
