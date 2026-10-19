# RUN-NOTES — xingchen-agi/xing4.0-29b-a4b:free

- Date: 2026-10-19. Runner: campaigniq_free_eval.py (provider-aware version).
- Result: **40/40** answered. P-40 hit an OpenRouter 429 on the first pass;
  one retry ~4 min later completed it.
- Spot-checks: P-09 correctly refused competitor-spend (not in warehouse);
  P-13 correctly refused TikTok spend (not in warehouse). No fabrication
  observed in spot-checks.
- Context: third free model in the series. Staged pick was Gemma 4 26b, but
  Google's OpenRouter shared pool stayed 429-throttled; Apoorv chose Xing 4.0
  29B (Xingchen, MoE) instead for lab diversity vs the two Nemotron runs.
- Note: runner edit during this run renamed `model` -> `model_arg` and missed
  one reference in the markdown compiler (NameError on the P-40 retry pass);
  fixed and the retry then completed 40/40.
