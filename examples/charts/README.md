# Example charts (relative values only)

Real charts from one user's history, rendered "share-safe": every axis is relative (indexed to a baseline, % of personal best, minutes vs. typical, or unlabeled 5-unit gridlines), so no absolute body or health values are shown. Use them as examples of the plot catalog (`docs/plot_catalog.md`), not as norms.

| File | What it shows | Pattern a coach looks for |
|---|---|---|
| `1_weight_by_week_of_year.png` | Weight by week of year, one line per year; dotted = interpolated gaps | Seasonality (losses Jan-Apr, regain Jun-Dec) |
| `2_training_calendar.png` | Cardio hours and strength days per month, heatmaps | January strength surges that fade by spring |
| `3_resting_hr_trend.png` | Resting HR, monthly median + 90-day rolling mean | Multi-year trend; bumps during low-training stretches |
| `4_daily_steps_by_year.png` | Median daily steps per year, indexed to an earlier baseline = 100 | Lifestyle step drop as an energy lever |
| `5_fitness_markers_vs_peak.png` | Watch VO2max estimate and auto-FTP, each scaled to its own peak | Fitness peaks and detraining |
| `6_sleep_patterns.png` | Sleep minutes vs. typical night, by quarter and weekday | Short-sleep quarters and nights |

To make your own share-safe versions: index each series to a baseline or its peak, drop absolute axis labels, and run a privacy check before publishing.
