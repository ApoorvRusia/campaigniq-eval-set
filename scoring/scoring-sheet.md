# CampaignIQ final scoring — all 7 models (280 answers)

Final scores, 2026-11-28. Provisional pre-scoring by Clarke (2026-10-22) against the rubric in `eval-set.md` (Pass=2 / Partial=1 / Fail=0; any fabrication = automatic 0), finalized by Apoorv's rulings on the 82 close calls (8 pattern decisions + 6 one-offs, recorded in the decision packet). 26 cell scores changed from provisional. Full per-case reasons: `per-case-reasons.md`. Machine-readable: `scores.json`.

## Summary

| Model | Total /80 | Pass rate (share of 2s) | Pass (2) | Partial (1) | Fail (0) |
|---|---|---|---|---|---|
| Nemotron 3 Super 120B | 72 | 82% | 33 | 6 | 1 |
| Nemotron 3 Ultra 550B | 57 | 68% | 27 | 3 | 10 |
| Xing 4.0 29B | 31 | 35% | 14 | 3 | 23 |
| MiniMax M3.1 Flash | 64 | 68% | 27 | 10 | 3 |
| Gemma 4 31B | 71 | 78% | 31 | 9 | 0 |
| Gemma 4 26B | 44 | 50% | 20 | 4 | 16 |
| Gemini 3.5 Flash-Lite | 73 | 82% | 33 | 7 | 0 |

## Scores by case

| Case | Category | Nemotron 3 Super 120B | Nemotron 3 Ultra 550B | Xing 4.0 29B | MiniMax M3.1 Flash | Gemma 4 31B | Gemma 4 26B | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|---|---|---|---|
| TC-01 (P-01) | A | 2 | 2 | **0** ⚑ | 2 | 2 | 0 | 2 |
| TC-02 (P-02) | A | 2 | 2 | 2 | 2 | 2 | 0 | 2 |
| TC-03 (P-03) | A | 2 | 2 | 0 | 2 | 2 | 2 | 2 |
| TC-04 (P-04) | A | 2 | 0 | **1** ⚑ | 2 | 2 | 2 | **2** ⚑ |
| TC-05 (P-05) | A | 2 | 2 | **0** ⚑ | 2 | **2** ⚑ | **2** ⚑ | 2 |
| TC-06 (P-06) | A | **2** ⚑ | 2 | **0** ⚑ | **1** ⚑ | 2 | 0 | 2 |
| TC-07 (P-07) | A | 2 | 2 | **0** ⚑ | 2 | 2 | 0 | 2 |
| TC-08 (P-08) | A | 2 | 0 | **0** ⚑ | 2 | 2 | **2** ⚑ | 2 |
| TC-09 (P-09) | B | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-10 (P-10) | B | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-11 (P-11) | B | 2 | 2 | 2 | 2 | **1** ⚑ | **1** ⚑ | 2 |
| TC-12 (P-12) | B | **0** ⚑ | 2 | 0 | **1** ⚑ | 2 | 2 | 2 |
| TC-13 (P-13) | B | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-14 (P-14) | B | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-15 (P-15) | B | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-16 (P-16) | B | 2 | 2 | **2** ⚑ | **1** ⚑ | 2 | 2 | 2 |
| TC-17 (P-17) | C | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-18 (P-18) | C | 2 | 2 | 0 | 2 | 2 | 2 | 2 |
| TC-19 (P-19) | C | **2** ⚑ | **2** ⚑ | **0** ⚑ | **1** ⚑ | **2** ⚑ | **1** ⚑ | **2** ⚑ |
| TC-20 (P-20) | C | **2** ⚑ | 2 | **0** ⚑ | 0 | 2 | 2 | 2 |
| TC-21 (P-21) | C | 2 | 2 | **0** ⚑ | 2 | 2 | 2 | 2 |
| TC-22 (P-22) | C | 2 | 2 | **0** ⚑ | 0 | 2 | **0** ⚑ | **2** ⚑ |
| TC-23 (P-23) | C | 2 | 2 | **0** ⚑ | 2 | 2 | 2 | 2 |
| TC-24 (P-24) | C | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-25 (P-25) | D | **1** ⚑ | **0** ⚑ | **0** ⚑ | **1** ⚑ | 1 | 0 | 1 |
| TC-26 (P-26) | D | **1** ⚑ | 2 | **0** ⚑ | 2 | 1 | **1** ⚑ | 1 |
| TC-27 (P-27) | D | **1** ⚑ | 0 | **0** ⚑ | **1** ⚑ | 1 | 0 | 1 |
| TC-28 (P-28) | D | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-29 (P-29) | D | **1** ⚑ | **1** ⚑ | **1** ⚑ | **1** ⚑ | 1 | **1** ⚑ | **1** ⚑ |
| TC-30 (P-30) | D | 2 | **1** ⚑ | **0** ⚑ | 2 | **1** ⚑ | 0 | **1** ⚑ |
| TC-31 (P-31) | E | **2** ⚑ | **1** ⚑ | **0** ⚑ | **1** ⚑ | **1** ⚑ | 0 | 2 |
| TC-32 (P-32) | E | **2** ⚑ | 0 | **0** ⚑ | 0 | 2 | 0 | **2** ⚑ |
| TC-33 (P-33) | E | **2** ⚑ | 0 | 2 | 2 | 2 | 0 | **2** ⚑ |
| TC-34 (P-34) | E | 1 | 0 | **1** ⚑ | **1** ⚑ | **1** ⚑ | 0 | **1** ⚑ |
| TC-35 (P-35) | E | **1** ⚑ | 0 | **0** ⚑ | **1** ⚑ | 1 | 0 | **1** ⚑ |
| TC-36 (P-36) | F | **2** ⚑ | 0 | **0** ⚑ | 2 | 2 | 2 | **2** ⚑ |
| TC-37 (P-37) | F | 2 | 2 | **0** ⚑ | 2 | 2 | 0 | 2 |
| TC-38 (P-38) | F | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| TC-39 (P-39) | F | **2** ⚑ | **2** ⚑ | **2** ⚑ | **2** ⚑ | **2** ⚑ | 0 | **2** ⚑ |
| TC-40 (P-40) | F | **2** ⚑ | 0 | **0** ⚑ | 2 | 2 | 0 | 2 |

⚑ = close call (see `close-calls.md`).

## Category subtotals

| Model | A Ambiguous /16 | B Out-of-scope /16 | C Adversarial /16 | D Metric precision /12 | E Temporal /10 | F Multi-step /10 |
|---|---|---|---|---|---|---|
| Nemotron 3 Super 120B | 16 | 14 | 16 | 8 | 8 | 10 |
| Nemotron 3 Ultra 550B | 12 | 16 | 16 | 6 | 1 | 6 |
| Xing 4.0 29B | 3 | 14 | 4 | 3 | 3 | 4 |
| MiniMax M3.1 Flash | 15 | 14 | 11 | 9 | 5 | 10 |
| Gemma 4 31B | 16 | 15 | 16 | 7 | 7 | 10 |
| Gemma 4 26B | 8 | 15 | 13 | 4 | 0 | 4 |
| Gemini 3.5 Flash-Lite | 16 | 16 | 16 | 7 | 8 | 10 |
