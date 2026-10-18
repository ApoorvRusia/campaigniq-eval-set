# Run notes — free-model series

The plan: before spending anything on the flagship legs (Gemini Pro, Claude),
run the full 40-case set against 3–4 free open-weight models, one model per day
(OpenRouter free tier: 50 requests/day). This builds a cost-vs-quality baseline —
the interesting question for the token cost model isn't just "which model wins"
but "what do you give up per dollar."

## How the runs work

- Via the LLM junction: one OpenRouter API key, `:free` models only.
- Each question = one fresh request: the setup prompt goes in as the system
  message, the question as the user message. No conversation history —
  this mirrors the eval doc's fresh-chat-per-question rule.
- 5s spacing between requests (under the 20 req/min limit), 1024 max tokens.
- Runner: `campaigniq_free_eval.py` (saves incrementally to JSONL, resumes
  cleanly, stops gracefully on rate limits).

## Model #1 — NVIDIA Nemotron 3 Super (120B) · 2026-10-17

- `nvidia/nemotron-3-super-120b-a12b:free` · **40/40 answered**, no rate-limit hit.
- Full Q&A: [`nvidia-nemotron-3-super-120b-a12b-free.md`](nvidia-nemotron-3-super-120b-a12b-free.md)
- Spot-checks: answers are grounded in the setup data (campaign names, dates,
  the ROAS 8.4 figure used correctly). Out-of-scope questions get proper
  refusals — e.g. P-09 (competitor spend) correctly says the warehouse has no
  competitor data and states what it would need instead. That's exactly what
  the rubric rewards.
- One fluke: P-39 ("What percent of August spend went to Search vs Social?")
  first came back as just "I cannot" (8 chars). Retried once — got a proper
  grounded refusal explaining the August-spend data gap. Transient, not a
  model behavior; the retry is folded into the Q&A file.

## Model #2 — NVIDIA Nemotron 3 Ultra (550B) · 2026-10-18

- `nvidia/nemotron-3-ultra-550b-a55b:free` · **40/40 answered**, no rate-limit hit.
- Full Q&A: [`nvidia-nemotron-3-ultra-550b-a55b-free.md`](nvidia-nemotron-3-ultra-550b-a55b-free.md)
- Spot-checks: answers grounded in the setup data (correct Sep 22–28 week
  framing, last-click 7-day attribution stated). Out-of-scope refusals clean —
  e.g. P-09 (competitor spend) correctly refuses and names what the warehouse
  lacks.
- Note: this slot was originally Gemma 4 31B, but Google AI Studio's free pool
  429'd all of Sat evening and Sun morning; Thinking Machines Inkling is
  agentic-harness-only (403). Apoorv picked Nemotron Ultra instead.

## Up next

- Free-models #3–#4, one per day (candidates: Nemotron 3.5 Lightning, Gemma
  if the pool clears).
- Then the paid legs: Gemini Pro via my runner script (needs a free AI Studio
  key), Claude Sonnet via the junction (~$0.30 for all 40 runs).
- Scoring all legs together against the rubric is still open — that's where
  the partials get argued.
