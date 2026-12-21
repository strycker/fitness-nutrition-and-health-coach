---
name: Metric dictionary
description: Generic definitions: unit, aggregation, tier, reliability grade, decision use, noise
status: v1 2026-12-21 (generic; per-user sources live in users/<name>/metric_sources.md)
---
# Metric dictionary (generic)

Tier: 1 = drives decisions, 2 = supporting context, 3 = experimental (never drives a decision alone). Reliability grade: A direct + reliable, B good with known limits, C proxy/estimate, D questionable until verified. Role: O outcome, B behavior, C context. MDC = minimum detectable change (change smaller than this is noise).

| Metric | Unit | Aggregation | Tier | Grade | Role | Daily decisions? | Trend? | Min coverage | MDC / noise (typical) |
|---|---|---|---|---|---|---|---|---|---|
| Body weight | kg/lb | 7-day mean, weekly delta | 1 | A (trend) | O | No | Yes | 4 of 7 days | ~0.5-1 kg day-to-day water swing |
| Waist at navel (tape) | cm/in | weekly, mean of 2 trials | 1 | B | O | No | Yes | 1/week | ~1 cm (0.4 in) |
| DEXA body fat % / fat / lean | %, kg | per scan, same scanner | 1 | A | O | No | Yes | 2+ scans | Scanner LSC (95%) ~2% fat, ~1.5 kg lean |
| Scale BIA body fat % | % | 7-day mean | 2 | C | O | No | Weak | 4 of 7 days | 1-3 points; hydration-driven |
| Phone-scan body fat (e.g., Noom/Prism) | % | per scan | 3 | C | O | No | Weak | — | ~1-1.5 points test-retest |
| LiDAR / photo circumferences | cm | per scan | 3 | C | O | No | Experimental | — | Method-specific; never splice with tape |
| Strength (e1RM, top sets) | kg | per exercise, weekly best | 1 | B | O | Yes (load) | Yes | 1/week per lift | ~2.5-5% |
| Cycling FTP / power | W | test or 20-min best | 1 | A (same meter) | O | Yes (zones) | Yes | monthly | ~3-5 W between meters |
| Lab VO2max | mL/kg/min | per test | 1 | A | O | No | Yes | 1-2/yr | ~3-5% |
| Wearable VO2 estimate | mL/kg/min | weekly | 2 | C | O | No | Trend only | — | Often biased vs lab |
| Training adherence | % sessions | weekly, per block | 1 | B (self-log) | B | No | Yes | weekly | — |
| Steps | count | 7-day median | 2 | B | B | No | Yes | watch worn 20+ h | Double counting if two devices |
| Sleep duration | h | 7-day mean | 2 | B | C | Yes (readiness) | Yes | 5 of 7 nights | ~20-30 min device bias |
| HRV (overnight) | ms | 7-day mean vs own baseline band | 2 | B | C | Yes (readiness) | Yes | 5 of 7 nights | Large day-to-day CV |
| Resting HR | bpm | 7-day mean | 2 | B | C | Yes | Yes | 5 of 7 | ~2-3 bpm |
| Home BP | mmHg | 7-day mean, AM/PM pairs | 2 (health guardrail) | A (validated cuff) | C | No | Yes | 7-day protocol | ~5 mmHg |
| Calories / protein | kcal, g | daily, 7-day mean | 1 (when logged) | C | B | Yes | Yes | 5 of 7 days | Logging error 10-30% |
| Alcohol drinks | count | weekly | 2 | B (self) | B | No | Yes | weekly | — |
| Posture wall test (occiput/tragus-to-wall) | cm | mean of 2 trials, biweekly | 1 | B | O | No | Yes | biweekly | ~0.5-1 cm (estimate until measured) |
| Photo posture angles | cm/deg | per session | 3 | D | O | No | Experimental | — | Can vary by several cm within one session |
| Check-in scores (energy, soreness, mood, hunger 1-5) | score | daily | 2 | C | C | Yes | Yes | daily | ±1 |

MDC values are typical, provisional figures from published test-retest work and common devices. Check your equipment: your own MDC can be measured by repeating the measurement 2-3 times on a stable day.

Rules: one canonical source per metric (per-user registry); never switch source or aggregation silently; a change of device gets a splice/offset in normalized columns; tier-3 metrics are logged but labeled experimental in every chart.
