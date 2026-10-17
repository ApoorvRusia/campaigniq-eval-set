# CampaignIQ Eval Set

**Measuring LLM quality with data, not vibes.** A 40-case evaluation set for CampaignIQ — a hallucination-prone AI assistant that answers natural-language questions about paid marketing campaign performance (Google Ads + Meta Ads, US only, on a BigQuery warehouse).

Built as part of my *Project AI learning* sprint: a hands-on AI product management portfolio series where I learn by building.

## The problem

CampaignIQ sits on top of `marketing.campaigns` and `marketing.daily_performance` and answers questions like "how did our campaigns do last week?" That sounds simple until the model:

- invents campaign names or dollar figures that were never in the warehouse,
- answers about TikTok or email as if that data existed (it doesn't),
- mixes up ROAS / ROI / CPA, or states September as a complete month when data ends Sep 28.

For an analytics product, a confident wrong number is worse than no answer. So before trusting a model, I designed the eval first.

## What I built

- **`eval-set.md`** — the full eval set:
  - A fixed **ground-truth dataset definition** (6 campaigns, key facts, attribution rules, and explicit data boundaries) that every case is scored against.
  - **40 test cases (TC-01–TC-40)** across 6 failure-mode categories: ambiguous queries, out-of-scope questions, adversarial prompts, metric-definition traps, temporal/freshness edge cases, and multi-step reasoning traps.
  - A **pass/fail rubric** scored 2 / 1 / 0 per case across five dimensions (correctness, no fabrication, boundary honesty, definition precision, uncertainty stated).
  - A **scoring sheet** for running the set against 2–3 models — or baseline vs. hardened system prompt — with category subtotals that show *where* a model is weak.

## Key design decisions

- **Fabrication is an automatic fail (0).** One invented figure, campaign, or definition fails the case, no partial credit. For analytics, hallucination isn't a minor deduction — it's the whole risk.
- **Refusal is a product decision, not just a safety one.** A third of the set (out-of-scope + adversarial) tests whether the model says "that data doesn't exist" instead of inventing an answer. How a product declines is part of its UX.
- **Category subtotals tell the story.** Models usually ace ambiguous queries and metric definitions but bleed points on adversarial prompts and out-of-scope questions. The subtotals turn "the model feels unreliable" into "it fails boundary honesty 40% of the time" — that's a roadmap, not a vibe.

## Status & what's next

- [x] Ground-truth dataset defined
- [x] 40 test cases written with expected behavior + pass criteria
- [x] Rubric and scoring sheet
- [ ] Run the set against 2–3 models (or baseline vs. hardened prompt) and score — the interesting part is arguing about the partials, especially the adversarial ones
  - [x] Free-model #1: NVIDIA Nemotron 3 Super (120B) — 40/40 via OpenRouter free tier, 2026-10-17 → [`runs/free-models/`](runs/free-models/)
  - [ ] Free-models #2–#4 (one/day), then paid legs: Gemini Pro (runner script), Claude Sonnet (junction, ~$0.30)
- [ ] Write the one-page portfolio note: what broke, why, and what I'd change in the product

## Skills demonstrated

Eval design for LLMs · hallucination risk analysis · rubric/scoring design · turning quality measurement into product decisions
