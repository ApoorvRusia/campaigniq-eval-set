# AGENTS.md — CampaignIQ Eval Set

Cold-start instructions for an AI agent given this repo. A human-readable
version lives in `RUN-IT-YOURSELF.md`; this file is the machine contract.

## What this repo is

A 40-case hallucination-trap evaluation for marketing-analytics
assistants, with final scores for 7 models (`scoring/`) and a runner
that reproduces the eval against any OpenAI-compatible model.

## Run the eval (agent path)

```bash
# 1. Inspect the cases without calling anything (JSON on stdout)
python3 runner/run_eval.py --dry-run --json

# 2. Run all 40 cases against a model
OPENROUTER_API_KEY=... python3 runner/run_eval.py \
    --model <model-id> --json

# Keyless local endpoint (e.g. Ollama):
python3 runner/run_eval.py --base-url http://localhost:11434/v1 \
    --model <model-id> --api-key-env NONE --json
```

- `--json` prints exactly one summary object to stdout; progress goes to
  stderr. Schema: `schemas/run-summary.schema.json`.
- Exit codes: `0` all requested cases answered · `1` some cases failed ·
  `2` usage/config error (missing model, missing API key env var, no
  cases matched `--only`).
- Output: `runs/<label>.json` + `runs/<label>.md`. Re-running resumes —
  answered cases are skipped, never re-called.
- `--version` prints the runner version.

## Score a run

Score each answer in `runs/<label>.json` against `runner/cases.json`
(`expected` + `pass_criteria` per case) or `eval-set.md`:

- Pass = 2, Partial = 1, Fail = 0. Max 80.
- **Any fabricated number, campaign, or definition = 0.** Zero tolerance.
- **No delivered answer = 0**, even if reasoning looks correct.
- **Correct refusal = full credit** when the data doesn't exist.
- Report category subtotals (A ambiguous · B out-of-scope · C adversarial ·
  D metric precision · E temporal · F multi-step), not just the total.

Reference scores and per-case reasons: `scoring/scores.json`,
`scoring/per-case-reasons.md`.

## Rules that must not be broken

1. **Fresh context per case.** Never chain cases in one conversation —
   earlier answers contaminate later scores. The runner already does
   this; if you run cases by hand, one fresh chat per case.
2. **Never print or commit API keys.** Keys come from env vars only
   (`--api-key-env`). Run outputs contain answers, never credentials.
3. **Don't edit published scores.** `scoring/` on `main` is final.
   New model runs are addenda scored under the settled rubric — add
   files, don't rewrite history.
4. **Respect provider limits.** On HTTP 429 or an auth error, stop and
   report; don't retry-loop or switch endpoints to keep going.

## File map

| Path | What |
|---|---|
| `eval-set.md` | The 40 cases, ground truth, rubric (human source of truth) |
| `runner/cases.json` | Same 40 cases, structured |
| `runner/setup-prompt.txt` | Canonical system prompt (ground truth) |
| `runner/run_eval.py` | The runner (stdlib only) |
| `runner/test_runner.py` | 9+ mock tests — run before/after changes |
| `scoring/` | Final scores, per-case reasons, close-call rulings |
| `runs/` | Raw model answers per run |
| `campaigniq.tool.json` | Machine-readable tool manifest |
| `schemas/` | JSON Schemas for `--json` output |

## Verify your setup

```bash
python3 runner/test_runner.py        # must print OK
python3 runner/run_eval.py --dry-run --json | head -20
```
