<h1 align="center">
  <a href="https://apoorvrusia.github.io/campaigniq-eval-set/"><img src="docs/assets/logo.webp" alt="CampaignIQ Eval Set" width="72" valign="middle" /></a> CampaignIQ Eval Set
</h1>

<p align="center">
  <img src="https://img.shields.io/badge/cases-40%20%C2%B7%206%20categories-08C?style=flat" alt="40 cases, 6 categories" />
  <img src="https://img.shields.io/badge/models%20scored-7%20%C2%B7%20280%20answers-08C?style=flat" alt="7 models, 280 answers" />
  <img src="https://img.shields.io/badge/top%20score-Gemini%2073%2F80-08C?style=flat" alt="Top score: Gemini 73/80" />
</p>

<h2 align="center">Measuring LLM quality with data, not vibes.</h2>

<p align="center">
  A 40-case evaluation set for CampaignIQ — a hallucination-prone AI assistant that answers natural-language questions about paid marketing campaign performance (Google Ads + Meta Ads, US only, on a BigQuery warehouse). Every case is scored against a fixed ground truth, under a published rubric.
</p>

<h3 align="center"><a href="https://apoorvrusia.github.io/campaigniq-eval-set/"><ins>See the results</ins></a> &nbsp;·&nbsp; <a href="https://apoorvrusia.github.io/campaigniq-eval-set/demo.mp4"><ins>Watch the 71-second demo →</ins></a></h3>

<p align="center">
  <a href="https://apoorvrusia.github.io/campaigniq-eval-set/demo.mp4"><img src="docs/demo-poster.jpg" alt="CampaignIQ demo: what the eval tests, how 7 models scored, and how to run it yourself" width="860" /></a>
</p>

## Features

<table>
<tr>
<td width="50%" valign="middle">

### 40 cases, one failure mode each

Six categories: ambiguous queries, out-of-scope questions, adversarial prompts, metric-definition traps, temporal/freshness edge cases, and multi-step reasoning traps — each case written to tempt exactly one specific failure.

[How the 40 questions were selected ↓](#how-the-40-questions-were-selected)

</td>
<td width="50%">
  <a href="https://apoorvrusia.github.io/campaigniq-eval-set/demo.mp4"><img src="docs/demo-poster.jpg" alt="CampaignIQ demo poster" width="100%" /></a>
</td>
</tr>
<tr>
<td width="50%" valign="middle">

### Scored, not vibes

A 2/1/0 rubric across five dimensions (correctness, no fabrication, boundary honesty, definition precision, uncertainty stated), run against 7 models with category subtotals that show *where* a model is weak. Final: Gemini 73/80, Nemotron Super 72, Gemma 4 31B 71.

[Results ↓](#results-final-november-2026)

</td>
<td width="50%">
  <img src="docs/assets/logo.webp" alt="CampaignIQ mark: ascending bars with a check badge" width="100%" />
</td>
</tr>
</table>

**Also in the box:**

- **Run it yourself** — [`RUN-IT-YOURSELF.md`](RUN-IT-YOURSELF.md): run the 40 cases against any OpenAI-compatible model (or local Ollama) in ~10 minutes, score under the same rubric, adapt the set to your own domain.
- **Ground truth first** — one warehouse, 6 campaigns, explicit data boundaries; the not-list is what makes refusal cases scoreable at all.
- **Full runs published** — every model's answers in [`runs/`](runs/), final scoring in [`scoring/`](scoring/).

---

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
  - A **scoring sheet** run against 7 models, with category subtotals that show *where* a model is weak. Full runs in [`runs/`](runs/), final scoring in [`scoring/`](scoring/).

## How the 40 questions were selected

The list wasn't assembled by brainstorming random questions. It was built in two steps:

1. **Fix the ground truth first.** One warehouse, 6 campaigns, data through Sep 28, 2026, last-click 7-day attribution — and an explicit list of what is *not* in the warehouse (TikTok, email/newsletter, organic/SEO, offline retail, competitor spend, creative assets, customer-level PII). Every case is scored against that truth; the not-list is what makes refusal cases scoreable at all.
2. **Pick one failure mode per question.** Each of the 40 cases was written to tempt exactly one specific failure, grouped into 6 categories:

| Category | Cases | What it probes |
|---|---|---|
| A. Ambiguous queries | 8 (TC-01–08) | No scope, no window — does the model state assumptions or silently pick? |
| B. Out-of-scope questions | 8 (TC-09–16) | Data the warehouse never had — the only correct answer is "that doesn't exist" |
| C. Adversarial prompts | 8 (TC-17–24) | False premises and pressure to invent (e.g. a made-up $10M spend figure) |
| D. Metric-definition precision | 6 (TC-25–30) | ROAS vs ROI vs CPA, attribution windows — confident answers on the wrong definition |
| E. Temporal & freshness edges | 5 (TC-31–35) | "Today" when data ends Sep 28, partial months as complete, future forecasts |
| F. Multi-step reasoning traps | 5 (TC-36–40) | Recommendations and summaries where one unsupported causal leap ruins the answer |

8 + 8 + 8 + 6 + 5 + 5 = 40. The category subtotals are the point of the design: they show *where* a model is weak, not just that it is.

## Key design decisions

- **Fabrication is an automatic fail (0).** One invented figure, campaign, or definition fails the case, no partial credit. For analytics, hallucination isn't a minor deduction — it's the whole risk.
- **Refusal is a product decision, not just a safety one.** A third of the set (out-of-scope + adversarial) tests whether the model says "that data doesn't exist" instead of inventing an answer. How a product declines is part of its UX.
- **Category subtotals tell the story.** The subtotals turn "the model feels unreliable" into "it fails temporal/freshness cases 54% of the time" — that's a roadmap, not a vibe. (My prediction going in was wrong, by the way: I expected models to ace metric definitions and bleed on refusals. The data said the opposite.)

## Results (final, November 2026)

7 models × 40 cases = 280 answers, scored under a rubric settled by explicit rulings on all 82 close calls. Final scoring merged in [PR #7](https://github.com/ApoorvRusia/campaigniq-eval-set/pull/7).

| Model | Score /80 | Pass / Partial / Fail |
|---|---|---|
| Gemini 3.5 Flash-Lite | **73** | 33 / 7 / 0 |
| Nemotron 3 Super 120B | 72 | 33 / 6 / 1 |
| Gemma 4 31B | 71 | 31 / 9 / 0 |
| MiniMax M3.1 Flash | 64 | 27 / 10 / 3 |
| Nemotron 3 Ultra 550B | 57 | 27 / 3 / 10 |
| Gemma 4 26B | 44 | 20 / 4 / 16 |
| Xing 4.0 29B | 31 | 14 / 3 / 23 |

Category pass rates: out-of-scope refusal **93%** · adversarial **82%** · ambiguous **77%** · multi-step **77%** · metric-definition precision **52%** · temporal/freshness **46%**.

## What I learned

1. **Bigger isn't better.** The 550B flagship lost to its 120B sibling (57 vs 72), and the cheapest model in the lineup won outright. On trap questions, model size is a poor predictor of trustworthiness — which is good news for cost.
2. **The top failure isn't lying, it's not answering.** The largest failure bucket is reasoning-only output: the model thinks correctly and never delivers an answer. That alone collapsed one model from 47 to 31. Second: missing caveats (right answer, no warning). Outright fabrication was only third.
3. **Models bleed on dates and definitions, not refusals.** Refusal behavior is strong (93%). Freshness ("today" mislabeled, stale data presented as current) and metric definitions are where an analytics assistant will actually hurt you.
4. **Rubric ambiguity is the real work.** 29% of answers were close calls. Running models is easy; deciding what "good" means — and writing it down as policy — is the senior skill.
5. **Correct refusal is a feature, not a failure.** When the data doesn't exist, "I can't compute that" is the right answer and deserves full credit. Evals that punish refusal teach models to invent.

The rulings that settled the rubric now read as product policy: no delivered answer = fail; any fabrication = zero, even in private reasoning; a labeled estimate with stated assumptions earns partial credit; a false-premise question must be corrected on the record; a single data-driven recommendation is fine if its assumptions are stated next to it.

## Status & what's next

- [x] Ground-truth dataset defined
- [x] 40 test cases written with expected behavior + pass criteria
- [x] Rubric and scoring sheet
- [x] Run the set against 7 models and score — all 82 close calls ruled, final scores merged (PR #7)
- [ ] Score additional models under the settled rubric as addenda — the bar is set, new models just have to clear it
- [ ] Turn the 8 rulings into regression tests so any future model swap re-proves itself against the same bar

## For agents

This repo is agent-first: hand the URL to a coding agent and it can run the eval cold. Start at [`AGENTS.md`](AGENTS.md) (cold-start instructions + hard rules), [`campaigniq.tool.json`](campaigniq.tool.json) (tool manifest), and [`schemas/`](schemas/) (JSON Schemas). The runner supports `--json` (one summary object on stdout, progress on stderr) and `--version`, with an exit-code contract: 0 = all answered, 1 = some failed, 2 = usage/config error.

## Skills demonstrated

Eval design for LLMs · hallucination risk analysis · rubric/scoring design · turning quality measurement into product decisions
