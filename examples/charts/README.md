# Example charts

Two sets: six share-safe charts built from real history with every value relative, and ten synthetic charts (made-up data) for other kinds of users.

## Share-safe charts: TRANSFORMED REAL DATA (relative values only)

Charts from a real history, rendered "share-safe": every axis is relative (indexed to a baseline, % of personal best, minutes vs. typical, or unlabeled 5-unit gridlines), so no absolute body or health values are shown. Use them as examples of the plot catalog (`docs/plot_catalog.md`), not as norms.

| File | What it shows | Pattern a coach looks for |
|---|---|---|
| `1_weight_by_week_of_year.png` | Weight by week of year, one line per year; dotted = interpolated gaps | Seasonality (for example, losses early in the year and regain later) |
| `2_training_calendar.png` | Cardio hours and strength days per month, heatmaps | New-year strength surges that fade |
| `3_resting_hr_trend.png` | Resting HR, monthly median + 90-day rolling mean | Multi-year trend; bumps during low-training stretches |
| `4_daily_steps_by_year.png` | Median daily steps per year, indexed to an earlier baseline = 100 | Lifestyle step drop as an energy lever |
| `5_fitness_markers_vs_peak.png` | Watch VO2max estimate and auto-FTP, each scaled to its own peak | Fitness peaks and detraining |
| `6_sleep_patterns.png` | Sleep minutes vs. typical night, by quarter and weekday | Short-sleep quarters and nights |

To make your own share-safe versions: index each series to a baseline or its peak, drop absolute axis labels, and run a privacy check before publishing.

## SYNTHETIC charts (made-up data)

Every chart in `synthetic/` uses invented data for the example profiles in `docs/example_profiles.md`, and says so in its footer. Regenerate them with `python synthetic/make_synthetic_charts.py OUTDIR`.

| File | Profile(s) | What it shows |
|---|---|---|
| `s01_weight_and_waist_inspiration.png` | Fat loss and fitness | About 27 lb and 4.7 in off the waist over 8 months, including a vacation blip, at roughly 0.8 lb/week |
| `s02_training_mix_by_profile.png` | Athlete, older adult, busy parent | Weekly training mix for a cyclist (deloads every 4th week), a 65-year-old (adds intervals after week 6) and a busy parent |
| `s03_beginner_step_ramp.png` | Beginner | Daily steps nearly tripling over 12 weeks, goal raised ~400 steps a week |
| `s04_resting_hr_by_profile.png` | Beginner, older adult, athlete | Resting HR compared with each person's own baseline |
| `s05_older_adult_strength.png` | Older adult (60+) | Chair stands and leg press rising, with a planned back-off week |
| `s06_glucose_post_meal_walk.png` | Type 2 diabetes / prediabetes | CGM glucose after dinner with and without a short walk |
| `s07_athlete_load_and_ftp.png` | Athlete | 3-weeks-on, 1-week-easy load blocks and FTP tests (about +8% in 16 weeks) |
| `s08_busy_parent_plan_vs_actual.png` | Busy parent | Planned sessions done or shortened over 12 weeks (about 92%) |
| `s09_limited_condition_walking_vs_pain.png` | Health condition that limits activity | Walking minutes progressed by a pain rule, with a flare and planned back-off |
| `s10_muscle_gain_dashboard.png` | Muscle gain / underweight | Weight up slowly, waist flat, strength up a lot |

These are illustrations of what progress *can* look like, not norms or promises.
