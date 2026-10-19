# RUN-NOTES — google-aistudio::gemini-3.5-flash-lite

- Date: 2026-10-19. Runner: campaigniq_free_eval.py (provider-aware version).
- Provider: google-aistudio (Apoorv's personal AI Studio key via the junction).
- Result: **40/40** answered, first pass, no retries needed.
- Context: the Flash leg was originally gemini-2.5-flash (404 — retired for new
  API users), then gemini-3.5-flash (persistent 429s), then
  gemini-3-flash-preview (persistent 429/503s, reached 21/40). Flash-lite had a
  clean quota bucket and completed uninterrupted.
- Spot-checks: P-09 correctly refused competitor spend; P-13 correctly refused
  TikTok spend. Answers are concise and grounded; no fabrication observed in
  spot-checks.
