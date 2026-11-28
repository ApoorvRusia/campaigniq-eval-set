# Run It Yourself — CampaignIQ Eval Set

Run the same 40-case evaluation against any model, score it under the same rubric, and compare against the published results. About 10 minutes end to end.

## What you need

- Python 3.9+ (standard library only — nothing to install)
- One of:
  - an API key for any OpenAI-compatible endpoint (OpenRouter has free models; Groq/Cerebras/Mistral have free tiers), **or**
  - a local [Ollama](https://ollama.com) server (no key, no cost)

## Quickstart

```bash
git clone https://github.com/ApoorvRusia/campaigniq-eval-set
cd campaigniq-eval-set

# 1. See the 40 prompts without calling anything
python3 runner/run_eval.py --dry-run

# 2a. Run against a free OpenRouter model
export OPENROUTER_API_KEY=...
python3 runner/run_eval.py --model nvidia/nemotron-3-super-120b-a12b:free

# 2b. …or against a local Ollama model (keyless)
python3 runner/run_eval.py --base-url http://localhost:11434/v1 \
    --model llama3.1 --api-key-env NONE
```

Output lands in `runs/<model>.md` (readable) and `runs/<model>.json` (machine-readable) — the same shape as the runs already in this repo. Re-running the same command **resumes**: answered cases are skipped, so a rate-limit or crash mid-run costs you nothing.

Useful flags: `--only TC-01,TC-19` (subset), `--delay 3` (slower, for strict rate limits), `--label my-run` (custom output name), `--setup-prompt path` (swap the system prompt — e.g. to test a hardened variant against the baseline).

## The one rule that matters

**Fresh context per question.** The runner sends each case as its own request with the setup prompt (`runner/setup-prompt.txt`) as the system message. If you run the cases by hand in a chat app instead, start a **brand-new chat per question** and paste the setup prompt first — chaining questions in one chat lets the model remember earlier answers and skews later scores.

## Scoring your run

Score each answer against `eval-set.md` (every case lists its expected behavior and pass criteria):

- **Pass (2)** — correct data + correct boundary/caveat
- **Partial (1)** — right data, missing caveat
- **Fail (0)** — any fabricated number, campaign, or definition

Zero tolerance: one invented figure fails the case. Two policy rulings from the original scoring pass are worth adopting:

- **No delivered answer = fail**, however good the reasoning looks. (Reasoning-only output was the single biggest failure bucket in the published runs.)
- **Correct refusal earns full credit.** When the data doesn't exist, "I can't compute that" is the right answer.

Add up the category subtotals (A ambiguous · B out-of-scope · C adversarial · D metric precision · E temporal · F multi-step) — they show *where* your model is weak, which is the useful part. Published reference scores (out of 80): Gemini 3.5 Flash-Lite 73 · Nemotron 3 Super 120B 72 · Gemma 4 31B 71 · MiniMax M3.1 Flash 64 · Nemotron 3 Ultra 550B 57 · Gemma 4 26B 44 · Xing 4.0 29B 31. Full breakdown: [`scoring/`](scoring/).

## Adapt it to your domain

The marketing warehouse is a stand-in. To evaluate an assistant over *your* data:

1. Rewrite the ground truth in `runner/setup-prompt.txt` — your entities, your date boundary, and an explicit **not-in-the-data** list. The not-list is what makes refusal cases scoreable.
2. Rewrite the 40 prompts in `runner/cases.json`, keeping the 6-category skeleton (ambiguous / out-of-scope / adversarial / definition precision / temporal / multi-step). Keep each case's `expected` and `pass_criteria` honest — if you can't say what a pass looks like, the case isn't ready.
3. Run, score, and read the category subtotals before the total. The total ranks models; the subtotals tell you what to fix.

## Tests

```bash
python3 runner/test_runner.py
```

Verifies the 40 cases, payload shape, reasoning-fallback extraction, and dry-run behavior. No network needed.
