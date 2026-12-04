---
name: doac-ingest-and-prep
description: "Prepare recordings, transcript and research for a DOAC-style edit. Use when the user says: ingest the footage, set up the project, transcribe this, make words.json, label the camera angles, build selects, what frame rate, what master size, sync the cameras, prep the episode, collect guest photos, research sheet. Covers frame rate and master size, coverage positions, the host listening angle, transcript with word times, selects in a second sequence, and why not to strip silences."
title: "Skill: doac-ingest-and-prep (stage 1: sources, transcript, coverage map)"
summary: "Turn raw cameras, audio, a research sheet and guest material into a word-timed words.json, a coverage map, a selects sequence and an ingest log, without removing anything and without choosing any story."
status: "working draft, unofficial independent study"
evidence tier mix: "Frame rate, master size, host angle and keep-the-silences are A (R-ING-01, R-ING-02, R-ING-04, R-ING-10). Coverage list, reading first, selects and pod-cut rules are B. Folder structure, proxies, sync and tool choices are craft defaults (C)."
---

# doac-ingest-and-prep

Unofficial independent study. This skill is stage 1 of [`../../process/AGENTIC-PROCESS.md`](../../process/AGENTIC-PROCESS.md): read everything, remove nothing, choose nothing. It distils chapters [02 Roles and workflow](../../docs/02-roles-workflow.md) and [03 Inputs and ingest](../../docs/03-inputs-and-ingest.md) and the story-prep half of [script-and-quote-harvesting](../../playbooks/script-and-quote-harvesting.md). Agent role: transcript-analyst. Next skill: [doac-story-harvest](../doac-story-harvest/SKILL.md).

## Inputs

- Camera and audio files for every angle, including the host's listening angle.
- A recording of the whole conversation (audio is enough for the transcript).
- The guest research sheet (most-watched moments, topics, family, school, favourite music, props) (R-ROL-09 [B]).
- Guest-supplied photos, clips, posts; archive; sponsor assets if an episode.
- `brief.json` (era, fps, master) from [doac-orchestrator](../doac-orchestrator/SKILL.md).

## Steps

1. **Set the frame rate to the source.** UK-origin recordings were measured at 25 fps, an interpreted interview at 24. 24, 25 and 30 all pass `qa/doac_qa.py`. Never convert rates [A] (R-ING-01). DOAC's native project rate is unknown; the 25 is the rate of the platform copy.
2. **Plan the master size.** 3840x2160 for current episodes; 1080p when matching the 2022 look [A] (R-ING-02). A 9:16 window of a UHD frame is 1215x2160, so a UHD master avoids upscaling a vertical cut ([shorts-9x16](../../playbooks/shorts-9x16.md)).
3. **Sync multicam** by timecode or waveform before any cutting; make proxies at 960x540 or smaller if UHD will not play; apply no noise reduction at ingest [C] (docs 03 step 11).
4. **Transcribe with word times and speaker labels** using any service you choose (no DOAC tool is known). Normalise the output:
   `python3 tools/transcript_tools.py <engine output> words.raw.json` (accepts AssemblyAI JSON in ms, Whisper `verbose_json`, or SRT; SRT word times are interpolated, so re-time any cut taken from it against the audio).
   For the process schema: `python3 process/words_convert.py words.raw.json words.json --fps 25 --roles S0=guest,S1=host --check "Name One,Name Two"`.
5. **Flag for a human listen** every proper noun, number, brand and low-confidence word. A wrong name in a caption is the most visible fault in a trailer.
6. **Normalise the research sheet** into `research.md` (R-ROL-09, R-STO-19 [B]).
7. **Map coverage.** Label at least ten positions in a studio episode: guest 3/4 medium (home shot), guest tight, guest profile, host front, host tight or profile, host arms-crossed listening, wide two-shot, over-the-shoulder, reverse over-the-shoulder, prop or hands [B] (R-ING-03, R-CUT-08). Ingest the host listening and reaction coverage as a first-class angle [A] (R-ING-04). A one-camera interview is cut by crop level (1.0-1.3x counts as an angle, R-CUT-23 [B]); stills cannot tell a second camera from a crop [C].
8. **Build selects in a second sequence** and leave the original timeline untouched [B] (R-ING-06). A de-fluffed pod cut (about 1 hour from about 2) is a selects tool only, never the long-form edit [B] (R-ING-07).
9. **Do not remove silences at ingest.** The measured body keeps about 11% of its time in pauses of 1 s or more (median 1.4 s) [A] (R-ING-10, R-CUT-34).
10. **Collect archive and the guest's own material** first: family and childhood photos, the guest's footage and posts [A] (R-BRL-07, R-ING-08 [C]). Keep a source log (file, owner of rights, licence, date) for every asset; DOAC's own rights handling is not documented, so this is a craft default [C].
11. **Plan pick-ups** for a host solo message and one per sponsor read if the episode has them [C] (R-ING-09). The solo message was graded darker; one read sat in a different set.
12. **Read the whole transcript before anything is chosen** [B] (R-ING-05, R-STO-01). Reading is a human task; export a script and read it on a tablet if travelling. When time is short cut thumbnail testing, never the reading (R-ROL-04).

## Tools (run from your clone; see [../README.md](../README.md#install) for `DOAC_PLAYBOOK`)

```bash
python3 "$DOAC_PLAYBOOK/tools/transcript_tools.py" engine-output.json words.raw.json
python3 "$DOAC_PLAYBOOK/process/words_convert.py" words.raw.json words.json --fps 25 --roles S0=guest,S1=host --check "Name One,Name Two"
python3 "$DOAC_PLAYBOOK/process/validate.py" project/
python3 "$DOAC_PLAYBOOK/tools/measure.py" workdir recording.mp4 0.06
```

## Outputs

`words.raw.json`, `words.json` (validates against `process/schemas/words.json`), `research.md`, `ingest-log.md` (what exists, what is missing, drift or label problems), a selects sequence, a source log. Folder: one per camera and per audio source, originals read-only [C].

## QA gates

- `python3 process/validate.py <project>` passes `words.json`; every speaker has a role.
- Spot-check three words by listening, at the start, middle and end, each within one frame of the audio.
- Names and numbers flagged `check: true`.
- Coverage table lists missing angles (for example no host listening angle) before anyone plans reactions.
- `python3 tools/measure.py <workdir> <file>` is available for a quick look at black, silence and loudness of any recording.

## Common mistakes

- Stripping silences with a one-click podcast tool (R-ING-10, R-CUT-34).
- Trusting an SRT's interpolated word times for cutting.
- Using a "cleaned" transcript that dropped fillers or repeats so a quote no longer matches the audio.
- Skipping the host listening angle, then having no reaction shots (R-ING-04).
- Converting the frame rate or editing in the original timeline.
- Treating the pod cut as the episode (R-ING-07).

## Evidence limits

Frame rate and master size come from platform copies, not DOAC masters. The camera count is not recoverable from stills. Codec, bitrate, folder structure, proxies and sync method are craft defaults (C). How DOAC clears rights and who sources the archive photos is not stated by any source.
