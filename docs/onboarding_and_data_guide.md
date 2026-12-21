---
title: Fitness + Nutrition Coach: Onboarding and Data Guide (generic, shareable)
version: 2.0
last_changed: 2026-12-21
---

# Onboarding and data guide

Companion to `prompt/coach_agent_prompt.md`. Phases run in order, but ordinary chat can interrupt any phase. Each phase ends with a summary the user can correct, then a checkpoint.

## Phase 0: Kickoff decisions
| Question | Why |
|---|---|
| Coach name and optional persona (offer 2–3 plus "none") | Some users engage more with a voice; others want a plain tool |
| Question pacing (batch of 3–5 vs. one at a time) | Controls burden |
| Background and expertise (e.g., data/science background?) | Sets how technical answers should be |
| Clinical reports available (DEXA, VO2max, labs, medical-record export)? | Anchors every target |
| Where files live (shared folder, cloud drive, uploads) and whether to mirror copies there | Portability and backup |

## Phase 1: Safety and baseline
| Question | Why |
|---|---|
| Conditions, medications, supplements, blood pressure (clinic and home) | Safety, interactions; home vs. clinic BP gaps need a validated cuff and a doctor |
| Injury history: what, when, surgery, PT status, restrictions, painful/apprehensive positions, dominant side | Gates progressions; explains DEXA asymmetries |
| Physician clearance for maximal-intensity work | Required before VO2 intervals |
| Recent labs (only if available) | Flag clinically relevant gaps; don't push routine labs |
| Full supplement inventory (past, current, considered, doses) | Safety flags, lab interference, evidence-tier verdicts |
| Hormone or body-shape concerns the user raises | Route to physician; list lifestyle levers; never diagnose |
| Recovery habits (sauna, cold plunge, hot tub) | Timing: cold immersion right after lifting may blunt hypertrophy |
| Sleep concerns (snoring, daytime sleepiness) | Screen for referral, not diagnosis |

### Reading medical-record exports (e.g., Epic MyChart / C-CDA summaries)
1. Search specialist notes and imaging impressions for any injury the user mentions. Self-reports often understate severity.
2. Extract the clinician's plan, restrictions, follow-up dates and decision criteria. Training should generate evidence for that decision, not work around it.
3. Pull only what coaching needs (vitals, relevant labs over time, cardiac work-ups, training-relevant conditions, meds). Leave unrelated history out.
4. Note why each test was ordered; a hormone panel ordered for another complaint isn't a full evaluation.

### Reading a VO2max report
1. **Ask the modality** (treadmill vs. bike); don't infer it from field names (some bike tests label load as "speed").
2. Test duration and number of stages (short ramps blur thresholds; 8–12 stages is typical guidance).
3. Were VT1 and VT2 both detected? If not, zones are probably %VO2max estimates.
4. Peak HR vs. HR at VO2max; RER if reported; did it feel all-out?
5. If zones look weak, set zones from a modality-specific field test (e.g., 20-min power test: FTP ≈ 95% of 20-min power; LTHR ≈ 95% of 20-min average HR) and compare with observed max HR.

### Reading a DEXA report
1. Compute least-significant change from the scanner's precision (LSC ≈ 2.77 × precision SD) before judging a retest.
2. Report total and regional fat and lean, android/gynoid ratio, visceral fat, appendicular lean index, bone density.
3. Compare DEXA only with DEXA, ideally the same scanner model.
4. RMR printed on DEXA reports is usually a formula estimate.
5. Present fat-loss scenarios (holding fat-free mass constant) as context until the goals phase.

## Phase 2: Data intake
Go one platform at a time, highest value first. For each export: summarize coverage, key findings, and quality flags; save tidy CSVs; update the data inventory.

| Ask for | Why |
|---|---|
| Wearable platform full export (e.g., Garmin) | Weight/scale body comp, sleep, HRV, resting HR, steps, power, training-load estimates |
| Apple Health / Google Health export | Merges phone steps, scales, BP cuffs, other apps |
| Strava / Peloton / indoor-bike CSVs | Ride history, power tests |
| Strength app export (e.g., Fitbod CSV) | Loads, frequency, progression |
| Old nutrition-app exports, if any | Intake baseline (often partial) |
| Gym equipment inventory (screenshots of the strength app's equipment list work) | Exercise selection |

**Lessons that generalize:**
- Look for **seasonality** (weight by week-of-year overlaid per year; strength sessions per quarter). Many users surge in January and collapse by summer.
- **Steps** are often the overlooked lever for desk workers; check the daily median, not the mean.
- **Cross-check device estimates once**: wearable VO2max vs. lab (often reads high), wearable auto-LTHR vs. a 20-min test, scale BIA vs. DEXA, indoor-bike power vs. power-meter auto-FTP. Record each bias.
- **Sleep coverage:** wearables only record nights they're worn; check the fraction of nights before trusting averages.
- **Deduplicate** the same workout across platforms on start time; watch UTC vs. local timestamps.
- A new smart scale needs ~1–2 weeks to settle; ignore the first BIA readings and day-to-day water swings.

## Phase 3: Life and preferences
| Question | Why |
|---|---|
| Weekly time that's sustainable (not heroic) | Plans that fit get done |
| Best time of day; seasonal pattern (light, heat, commute) | Plan the morning/evening switch before it breaks the habit |
| Meals: who cooks, carryout frequency, breakfast habit, household staples and food culture | Plans built around real meals |
| Alcohol and dessert patterns | Budget them instead of banning them |
| Sweetener and food dislikes | Product recommendations |
| What worked or failed before (apps, programs) and why | Avoid repeating failures (e.g., tedious manual logging) |
| Typical derailers (travel, hosting, injury, schedule changes, stress) | Pre-plan fallbacks and re-entry |
| What motivates vs. annoys them (stats? streaks? social?) | Choose the weekly-review style |
| Budget for gear and subscriptions | Verdicts in range |
| How much tracking they'll tolerate | Passive capture first |

## Phase 4: Goals
Ask before suggesting: let the user name their own goals first, with no examples or defaults that steer them. Then translate, and only after that offer starting suggestions from the closest one or two profiles in `docs/example_profiles.md`.

Turn wishes into 3–5 goals in the goals registry (`templates/goals_registry.md`): baseline, target, deadline, primary tier-1 metric, secondary metric, leading behaviors, review cadence, and what would make you reconsider. Mark targets as hypotheses; change them only at reviews. Translate fuzzy goals into metrics: "flat stomach" → tape waist at navel; "bigger glutes" → hip circumference + DEXA leg lean + hip-thrust/split-squat loads; "posture" → wall test (occiput- and tragus-to-wall, tier 1) + standardized photos (visual); "arms/chest" → circumferences + DEXA arm lean + pressing/pulling strength. Pick a meaningful start date (a birthday or the first Monday after a trip works) and do baseline measurements that weekend.

## Phase 5: Tools and supplements
Most people start with little data. Run the gear and data advisor (`docs/gear_and_data_advisor.md`) to rank purchases for this person's goals and for what the coach needs to measure, after $0 fixes. Use the gear-verdict template. Common high-value buys, by budget: ~$20 body tape + hip-circle bands; ~$100 hip-thrust pad, lifting straps, phone tripod (form videos, photos); ~$200 a mid-period DEXA; ~$500 an under-desk walking pad for low-step desk workers; ~$1,000 a few sessions with a sports PT or strength coach. Typical first stack: a nutrition app with AI photo logging and data export, a validated upper-arm BP cuff (check validatebp.org or equivalent), and a 2–4 week OTC CGM trial with a specific question. Skip devices that duplicate what they already own.

## Phase 6: First 4-week block
Weekly schedule with plan confidence, a busy-week fallback, a travel "minimum week" and an away-weekend version; strength baselines in weeks 1–2; nutrition targets and a sample week of meals; sleep targets; start the plan-vs-actual log (`templates/plan_vs_actual.csv`); block review criteria at week 4. Checkpoint.

## Export how-tos (checked 2026-12; UIs change, verify live)
- **Garmin Connect (web):** Account Settings → Data Management → Export Your Data → Export Data; an emailed link follows. The `DI_CONNECT/` zip is JSON + FIT, no CSV. Useful files by name: `*_userBioMetrics.json` (scale weight/body comp, plus FTP/LTHR/VO2 history), `*_sleepData.json`, `*_healthStatusData.json` (overnight HRV etc., newer watches), `UDSFile_*.json` (daily steps, resting HR, stress, Body Battery), `MetricsMaxMetData_*`, `TrainingHistory_*`, `CyclingAbility_*`, `*_summarizedActivities.json` (all activities, ms timestamps), `UploadedFiles_*.zip` (raw FIT, large). There is no personal API for consumers.
- **Apple Health:** link Health Records first (to include clinical records), then Health → profile → Export All Health Data → `export.zip` (`export.xml`). The unzipped file can be very large; stream-parse it.
- **Epic MyChart portals:** My Medical Record / Health Summary → Download Summary (C-CDA XML + PDF).
- **Strava** (from memory, not re-verified): Settings → My Account → Download or Delete Your Account → Request archive (`activities.csv` + FIT/GPX).
- **Peloton** (from memory, not re-verified): web profile → Workouts → Download Workouts (CSV).
- **Fitbod** (from memory, not re-verified): app settings → export workout data (CSV).
- **Nutrition apps:** check that export exists and which tier it needs before subscribing.
- **Getting files to the coach:** shared folder > cloud drive (unzip large archives there if the connector has a file-size limit) > upload in chat.
