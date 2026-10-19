# RUN-NOTES — google-aistudio::gemma-4-26b-a4b-it

- Date: 2026-10-19. Runner: campaigniq_free_eval.py (provider-aware version).
- Provider: google-aistudio (Apoorv's personal AI Studio key via the junction).
- Result: **40/40** answered. 4 questions hit transient Google 500s on the
  first pass; a second pass completed them.
- Spot-checks: P-09 correctly refused competitor spend; P-13 correctly refused
  TikTok spend. Answers include the model's <thought> reasoning trace followed
  by the final answer; no fabrication observed in spot-checks.
- Note: the model's answers are verbose (3.5-4k chars typical) with explicit
  reasoning traces.
