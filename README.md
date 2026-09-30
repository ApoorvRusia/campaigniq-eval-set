# CampaignIQ Eval Set

An eval set for **CampaignIQ**, a hallucination-prone marketing-analytics Q&A assistant.
AI Product Management portfolio project — built to learn how to measure LLM quality with data, not vibes.

## What's inside

- `eval-set.md` — 40 test cases across 6 failure-mode categories:
  - Ambiguous queries (TC-01–TC-08)
  - Out-of-scope questions (TC-09–TC-16)
  - Adversarial prompts (TC-17–TC-24)
  - Metric-definition precision traps (TC-25–TC-30)
  - Temporal & freshness edge cases (TC-31–TC-35)
  - Multi-step reasoning traps (TC-36–TC-40)
- Each case has expected behavior and pass/fail criteria — fabrication is an automatic fail.
- Pass/fail rubric + scoring sheet for comparing 2–3 models or prompt versions.

Part of the "Project AI learning" weekend sprint.
