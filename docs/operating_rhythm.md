---
name: Operating rhythm (daily / weekly / monthly / quarterly)
status: v1, 2026-12-18. Open questions at bottom. Generic; each user's choices go in users/<name>/coach_settings.md.
---
# Coach operating rhythm (draft)

Principle: the user logs in their own apps; the coach reads exports and short check-ins, and replies with as little as it can. One decision per day, one review per week, one report per month.

## Inputs by cadence
| Cadence | Input | Source | Effort |
|---|---|---|---|
| Daily (morning) | Check-in: energy, soreness, mood, hunger (1–5) + Garmin morning numbers (sleep h, overnight HRV, resting HR) + flags (pain, alcohol, travel, illness) | User types one line | ~30–60 s |
| Daily (passive) | Workouts, food, steps, weight | Fitbod, MacroFactor, Garmin/Peloton/Strava, smart scale | Logging the user does anyway |
| Weekly | MacroFactor export; Fitbod CSV; waist measurement; (Garmin data via Apple Health auto-export if Health Auto Export is set up) | User upload / automation | ~5 min |
| Weekly (BP, if flagged) | Home BP readings | Omron -> Apple Health | — |
| Monthly | Apple Health full export (unless automated); Garmin full export (HRV, VO2, training load: Garmin's export arrives by email, slow); progress photos; Strava/Peloton CSVs if used | User upload | ~15 min |
| Quarterly | Target review; labs or DEXA when scheduled | User + coach | ~30 min |

## Outputs by cadence
| Cadence | Output | Size |
|---|---|---|
| Daily | Next-24-hour call: train (which session + one key target) / easy / rest; one nutrition cue; one short insight or trend; one plot (rotating through the plot catalog); one education item (tip or study summary + link, evidence-graded); overtraining flag if triggered | ≤5 lines + 1 plot |
| Weekly | Stats review: numbers vs targets, 2–3 insights, 1 surprise, balance ledger (general/comeback_protocol.md §5), next week's plan (sessions by day, protein/calorie target) | 1 screen + optional chart |
| Monthly | Progress report with charts (weight trend, waist, strength, recovery, adherence), experiment results, adjustments | Report + charts |
| Quarterly | Milestone check vs targets; re-plan the next block | Doc |

## Rules
- Daily reply never exceeds 5 lines unless asked or a safety flag fires.
- Missed check-ins: coach falls back to the weekly plan; no nagging.
- Overtraining rule and loss-rate band: see the user's profile.

## Example configurations
Three illustrative setups; pick pieces from any of them.

**Data-minded, morning person:**
- Morning check-in; weekly upload Sunday evening, review Monday morning; weekly plan is the baseline and daily calls adjust it; weekly nudges allowed when expected data is missing; daily check-ins live in their own thread, separate from design and analysis.
- Away weekends (e.g., regular weekend trips) get a dedicated "away" template in the weekly plan rather than being treated as missed days.
- Implication: plot catalog must grow to 30+ so a daily plot doesn't repeat within a month.

**Busy parent:** no daily check-in; a 2-line text after each session; weekly review Sunday night in 10 minutes; plan-vs-actual is the main metric.

**Endurance athlete in a build block:** daily check-in with HRV and sleep; weekly review tied to the training block; monthly field test; plots focus on load vs. recovery.
