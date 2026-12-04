---
title: Run ledger (example)
summary: One line per agent run: who, what, which artifact, which tier
status: example fixture; fictional guest
evidence tier mix: A, B and C labelled per line
---

# Run ledger

| time | stage | agent | task | artifact in | artifact out | tier of the claims relied on | result |
|---|---|---|---|---|---|---|---|
| 2026-12-01 09:10 | 0 | orchestrator | read brief, ask four stop-and-ask questions | brief.json | brief.json (G0 approved) | n/a | done |
| 2026-12-01 10:40 | 1 | transcript-analyst | transcript with word times and speakers | sources/audio-mix.wav | words.json | Craft default | done; 2 names flagged check |
| 2026-12-02 11:00 | 2 | story-editor | three hook candidates, value, low point | words.json | story-plan.json | B Insider (single witness) | director chose H1 (G1 approved) |
| 2026-12-02 15:30 | 4 | cut-planner | dialogue foundation for the first 24.6 s | story-plan.json, words.json | cut-plan.json | A Measured | done |
| 2026-12-03 09:00 | 5 | broll-researcher | eight B-roll items | cut-plan.json | broll-plan.json | A and B | two need clearance |
| 2026-12-03 10:20 | 6 | caption-designer | captions and graphics | cut-plan.json | overlays.json | A Measured | check_design 0 FAIL, 0 WARN |
| 2026-12-03 11:00 | 7 | sound-designer | sound plan | cut-plan.json | sound-plan.json | A and B, nothing heard | needs a human listen |
