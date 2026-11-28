#!/usr/bin/env python3
"""Run the CampaignIQ 40-case eval set against any OpenAI-compatible model.

Each case is sent as its own fresh request (setup prompt as the system
message, the case question as the user message) — chaining cases in one
conversation lets the model remember earlier answers and skews scores.

Works with any OpenAI-compatible chat-completions endpoint: OpenRouter,
Groq, Cerebras, Mistral, a local Ollama server, etc.

Examples:
  # OpenRouter (free models exist)
  export OPENROUTER_API_KEY=...
  python3 runner/run_eval.py --model nvidia/nemotron-3-super-120b-a12b:free

  # Local Ollama (no key needed)
  python3 runner/run_eval.py --base-url http://localhost:11434/v1 \
      --model llama3.1 --api-key-env NONE

  # Just print the prompts, call nothing
  python3 runner/run_eval.py --dry-run

Output: runs/<label>.json (machine-readable) and runs/<label>.md
(human-readable, same shape as the runs already in this repo).
Re-running with the same --label resumes: answered cases are skipped.

Exit codes: 0 = all requested cases answered, 1 = some cases failed,
2 = usage/config error.

Agent mode: --json prints one machine-readable summary object to stdout
(progress goes to stderr); --version prints the runner version. See
AGENTS.md and campaigniq.tool.json at the repo root.
"""

__version__ = "1.1.0"

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent


def load_cases(path):
    cases = json.loads(Path(path).read_text())
    if not cases:
        raise SystemExit(f"no cases found in {path}")
    return cases


def build_payload(model, system_prompt, question):
    return {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
    }


def extract_answer(response_json):
    """Pull the answer text out of a chat-completions response.

    Some reasoning models return an empty `content` with the real output
    in `reasoning_content`/`reasoning` — fall back to that so the run
    records what the model actually produced.
    """
    choices = response_json.get("choices") or []
    if not choices:
        return ""
    msg = choices[0].get("message") or {}
    content = (msg.get("content") or "").strip()
    if content:
        return content
    for key in ("reasoning_content", "reasoning"):
        val = (msg.get(key) or "").strip()
        if val:
            return val
    return ""


def call_model(base_url, api_key, payload, timeout=120):
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json",
            **({"Authorization": f"Bearer {api_key}"} if api_key else {}),
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def render_markdown(label, model, answers):
    lines = [
        f"# CampaignIQ eval — {model}",
        "",
        f"Run {date.today().isoformat()}. Answered: {len(answers)}/40. "
        "Fresh context per question; setup prompt as system message.",
        "",
    ]
    for a in answers:
        lines.append(f"## {a['id']} — {a['prompt']}")
        lines.append("")
        lines.append(a["answer"] or "*(no answer returned)*")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--model", default="", help="model id at the endpoint")
    ap.add_argument("--base-url", default="https://openrouter.ai/api/v1",
                    help="OpenAI-compatible base URL (default: OpenRouter)")
    ap.add_argument("--api-key-env", default="OPENROUTER_API_KEY",
                    help="env var holding the API key, or NONE for keyless "
                         "endpoints like local Ollama")
    ap.add_argument("--label", default="", help="output label (default: model id, slugified)")
    ap.add_argument("--cases", default=str(HERE / "cases.json"))
    ap.add_argument("--setup-prompt", default=str(HERE / "setup-prompt.txt"))
    ap.add_argument("--out-dir", default=str(REPO / "runs"))
    ap.add_argument("--only", default="", help="comma-separated case ids, e.g. TC-01,TC-19")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    ap.add_argument("--dry-run", action="store_true", help="print prompts, call nothing")
    ap.add_argument("--json", action="store_true",
                    help="machine-readable summary on stdout (progress on stderr)")
    ap.add_argument("--version", action="store_true", help="print version and exit")
    args = ap.parse_args(argv)

    if args.version:
        print(__version__)
        return 0

    log = (lambda *a: print(*a, file=sys.stderr)) if args.json else print

    cases = load_cases(args.cases)
    if args.only:
        wanted = {s.strip() for s in args.only.split(",")}
        cases = [c for c in cases if c["id"] in wanted]
        if not cases:
            print(f"no cases match --only {args.only}", file=sys.stderr)
            return 2
    system_prompt = Path(args.setup_prompt).read_text().strip()

    if args.dry_run:
        if args.json:
            print(json.dumps({
                "dry_run": True,
                "cases": [{"id": c["id"], "category": c["category"],
                           "prompt": c["prompt"]} for c in cases],
                "system_prompt_chars": len(system_prompt),
            }, indent=2))
        else:
            for c in cases:
                print(f"--- {c['id']} [{c['category']}] {c['prompt']}")
            print(f"\n{len(cases)} case(s); system prompt: {len(system_prompt)} chars")
        return 0

    if not args.model:
        print("--model is required (or use --dry-run)", file=sys.stderr)
        return 2
    api_key = ""
    if args.api_key_env.upper() != "NONE":
        api_key = os.environ.get(args.api_key_env, "")
        if not api_key:
            print(f"env var {args.api_key_env} is not set "
                  f"(use --api-key-env NONE for keyless endpoints)", file=sys.stderr)
            return 2

    label = args.label or args.model.replace("/", "-").replace(":", "-")
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / f"{label}.json"
    md_path = out_dir / f"{label}.md"

    answers = []
    done_ids = set()
    if json_path.exists():
        answers = json.loads(json_path.read_text())
        done_ids = {a["id"] for a in answers if a.get("answer")}
        log(f"resuming: {len(done_ids)} case(s) already answered")

    failures = 0
    for c in cases:
        if c["id"] in done_ids:
            continue
        payload = build_payload(args.model, system_prompt, c["prompt"])
        try:
            resp = call_model(args.base_url, api_key, payload)
            answer = extract_answer(resp)
            if not answer:
                failures += 1
                print(f"{c['id']}: empty answer", file=sys.stderr)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            failures += 1
            answer = ""
            print(f"{c['id']}: request failed: {e}", file=sys.stderr)
        answers = [a for a in answers if a["id"] != c["id"]]
        answers.append({"id": c["id"], "category": c["category"],
                        "prompt": c["prompt"], "answer": answer})
        answers.sort(key=lambda a: a["id"])
        json_path.write_text(json.dumps(answers, indent=2))
        md_path.write_text(render_markdown(label, args.model, answers))
        log(f"{c['id']}: {'ok' if answer else 'FAILED'}")
        if args.delay:
            time.sleep(args.delay)

    answered = sum(1 for a in answers if a.get("answer"))
    exit_code = 1 if failures else 0
    if args.json:
        print(json.dumps({
            "model": args.model,
            "label": label,
            "answered": answered,
            "total": len(cases),
            "failures": failures,
            "answers_json": str(json_path),
            "answers_md": str(md_path),
            "exit_code": exit_code,
        }, indent=2))
    else:
        print(f"\ndone: {answered}/{len(cases)} answered -> {md_path}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
