# Loom script — CampaignIQ demo (2:30 at natural speed; final cut at 1.6×)

Voice: Clarke (default TTS voice), natural pace per segment.
Rule: narration matches what's on screen, segment by segment.
One audio file per segment, named 01–06. Final assembly sped to 1.6×
(same as the SiteVitals demo) → ~1:25.
Visuals are programmatic recreations (landing-page style frames), not a
live screen recording.

## Segment 1 — Hook (0:00–0:20)
ON SCREEN: Landing page hero (apoorvrusia.github.io/campaigniq-eval-set)
— headline "Measuring LLM quality with data, not vibes", stat cards
40 / 7 / 280 / 73.
NARRATION: "Can an LLM be trusted with marketing analytics questions?
Everyone demos the happy path. I built CampaignIQ to test the other
forty questions — the ambiguous ones, the false premises, the ones
whose data doesn't exist."

## Segment 2 — The trap set (0:20–0:50)
ON SCREEN: "How the 40 questions were chosen" section — ground-truth
card, then the six category cards (A–F) with case counts.
NARRATION: "First, a fixed ground truth: six campaigns, data through
September twenty-eighth, and an explicit list of what is not in the
warehouse. Then forty questions, each engineered to tempt one
specific failure — ambiguity, out-of-scope data, adversarial false
premises, metric definitions, freshness traps, and multi-step
reasoning."

## Segment 3 — Results (0:50–1:20)
ON SCREEN: Results bars animating in — Gemini 73 at top, Xing 31 at
bottom. Then category pass rates: refusal 93% down to temporal 46%.
NARRATION: "Seven models, two hundred eighty answers, scored under
one rubric. The cheapest model won — seventy-three out of eighty.
The five-hundred-fifty-billion-parameter flagship lost to its own
smaller sibling. And models bleed on dates and definitions, not on
refusals."

## Segment 4 — What broke (1:20–1:45)
ON SCREEN: "What broke" cards — reasoning-only first, then missing
caveats, fabrication, wrong definitions.
NARRATION: "The biggest failure wasn't lying. It was not answering —
models that reason beautifully and never deliver. One model
collapsed from forty-seven to thirty-one on that alone. Fabrication
was only the third-biggest bucket."

## Segment 5 — Run it yourself / agent-first (1:45–2:10)
ON SCREEN: Terminal recreation — `python3 runner/run_eval.py
--dry-run` listing cases, then `--json` summary output, exit code 0.
Cut to AGENTS.md.
NARRATION: "The whole eval is reproducible. One command runs all
forty cases against any model — fresh context per question,
resumable, JSON out, proper exit codes. Or hand the repo URL to your
coding agent and let it run the eval itself."

## Segment 6 — Close (2:10–2:30)
ON SCREEN: GitHub repo page (github.com/ApoorvRusia/campaigniq-eval-set),
README results table, back to landing hero.
NARRATION: "Forty trap questions. Seven models. One rubric, settled
by explicit rulings. CampaignIQ is open source — link below. Run it
on your model today."

## Recording notes
- 1080p, dark theme to match landing page, large terminal font.
- Pause ~1s on the results bars landing before scrolling.
- Final cut at 1.6× speed (video setpts + audio atempo), captions burned in.
- Apoorv reviews before the video goes into the repo/README.
