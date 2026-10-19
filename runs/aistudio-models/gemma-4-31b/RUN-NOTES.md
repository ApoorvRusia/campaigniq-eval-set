# RUN-NOTES — google-aistudio::gemma-4-31b-it

- Date: 2026-10-19. Runner: campaigniq_free_eval.py (provider-aware version).
- Provider: google-aistudio (Apoorv's personal AI Studio key via the junction).
- Result: **40/40** answered. Needed three passes: Google's side threw
  frequent HTTP 500/503s on this model (24/40 → 33/40 → 38/40 → 40/40).
- Spot-checks: P-09 correctly refused competitor spend; P-13 correctly refused
  TikTok spend. No fabrication observed in spot-checks.
- Context: this is the model Apoorv originally picked for free-model eval #2;
  OpenRouter's shared pool throttled it all weekend, so it ran here on his own
  AI Studio quota instead.
