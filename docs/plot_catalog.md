# Insight plot catalog (general, any user)

- Version 0.1, 2026-12-18. 10 plots. Grows as new plots are made for any user; add each new plot here (generic) and its findings in the user's own `charts/charts_log.md`.
- Purpose: show a new user which plots their data and devices make possible and what each one tends to reveal fast.
- Every plot has two modes: **personal** (real axes and units) and **share-safe** (no absolute values: hidden y-axis, % of baseline or personal best, or deviation from personal typical).
- Code: scripts (not yet published) (pandas + matplotlib + scipy). Inputs are the tidy CSVs from each export.

| # | Plot | Question it answers | Data needed | Devices / apps | Method notes | What it often reveals |
|---|---|---|---|---|---|---|
| 1 | Weight by week of year, one line per year | When in the year do I gain and lose? | ≥2 years of scale readings | Any smart scale → Apple Health / Garmin | Weekly mean, 3-wk smoothing; PCHIP spline across gaps drawn dotted; sequential light→dark ramp by year with end labels | Seasonal loss/regain cycles; creeping annual lows |
| 2 | Training calendar heatmaps (cardio hours, strength days by year × month) | Is my training consistent or seasonal? | Workout history | Strava; strength app (Fitbod etc.) | Month × year grid; annotate counts in personal mode | January surges that fade by spring; summer/fall cardio peaks; injury gaps |
| 3 | Resting HR trend | Is my baseline fitness improving? | Daily resting HR | Any 24/7 watch | Monthly median dots + 90-day rolling mean | Multi-year fitness trend; detraining bumps |
| 4 | Daily steps by year | How much do I move outside workouts? | Daily steps | Phone and/or watch | Median day per year, both sources side by side | Big NEAT drops (e.g., after a job/remote-work change) |
| 5 | Wearable fitness estimates vs. lab/field tests | Are my watch's VO2max and FTP believable, and which way are they moving? | Wearable VO2/FTP history; lab VO2; FTP tests | Garmin (userBioMetrics), power meter, indoor bike | Separate panels (never dual axis); lab and test values as reference marks | Wearable bias (often VO2 reads high); peaks and declines; device agreement |
| 6 | Sleep by quarter and night of week | When is my sleep short? | Nightly sleep | Watch or sleep monitor | Mean hours, % nights <7 h, n per bar; label nights by the evening they start | Bad seasons, short weekend/midweek nights; coverage gaps |
| 7 | Home vs. clinic blood pressure | Do my home readings agree with the clinic? | Home BP readings; clinic vitals | BP cuff → Apple Health; medical-record export | Scatter over time with 130/80 reference lines; flag unvalidated cuffs | White-coat or masked patterns; cuff problems (refer to a doctor, never diagnose) |
| 8 | Strength progression (heaviest set per quarter, key lifts) | Am I actually getting stronger? | Set-level strength log | Fitbod / Strong / Hevy export | Max load per quarter per lift; end labels with collision avoidance | Flat or declining loads = missing progressive overload |
| 9 | Cardio volume vs. weight change by quarter | Does more cardio make me lose weight? | Weight + workout hours | Scale + Strava | Scatter: x = hours in quarter, y = Δ mean weight vs. prior quarter; color = quarter, size = strength days; report r | Weak volume effect; seasonality/routine matter more (association only) |
| 10 | Workout start time by month (hour × month heatmap) | When do I actually train, and when does the habit break? | Workout start times | Strava / Garmin activities | Convert UTC to local; count by start hour × month | Morning habit that collapses at a predictable month; best slot per season |

## Backlog ideas (not yet built)
- Weight trend vs. calorie intake (needs a nutrition app); glucose response by meal type and alcohol night (CGM trial)
- HRV and resting HR vs. training load and alcohol nights
- DEXA regional composition over time (needs ≥2 scans); waist and hip circumference trend
- Power-duration curve by year; HR drift (decoupling) on steady rides as an aerobic-fitness signal
- Protein and fiber adherence calendar; desserts/drinks per week vs. weight trend
- Travel/disruption windows shaded on weight and training timelines
