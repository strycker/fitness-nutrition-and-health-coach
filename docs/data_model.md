---
name: Data model: raw vs normalized values
status: v1, 2026-12-21 (generic)
---
# Data model: raw values stay raw

Rule: canonical source files and raw values are never modified. Every adjustment (gap-filling from a second source, calibration, unit fixes, outlier flags) lives in separate normalized columns, with the method recorded. Calibrating to a medical reference (e.g., DEXA) needs the user's OK first.

## Long ("tidy") observations table
One row per metric per day (or per reading), e.g. `users/<name>/data/observations.csv`:
| Column | Example | Notes |
|---|---|---|
| date | 2027-01-12 | Local date (user's time zone) |
| metric | steps | Controlled vocabulary (steps, weight_lb, bf_pct, waist_cm, rhr, hrv_ms, sleep_h, sbp, dbp, ...) |
| source | garmin_watch | Device/app that produced the raw value |
| raw_value | 3120 | Exactly as exported |
| unit | count | |
| is_canonical | true | Whether this source is the agreed source of truth for this metric |
| value_norm | 7480 | Value used in charts/analysis |
| norm_method | fill_from_iphone | none, fill_from_<source>, calib_<ref>_<version>, outlier_excluded, unit_fix |
| norm_version | v1 | Bump when a method changes so old charts stay reproducible |
| flag | watch_not_worn | Free-text or controlled flags: travel, jet_lag, illness, creatine_start, device_change |

## Typical methods
- **Gap fill:** e.g., use iPhone steps on days the watch wasn't worn (watch worn under X hours). Optionally scale by the median watch/phone ratio on days both exist; record the ratio in norm_version notes.
- **Device-change splicing:** when a new device reads systematically different (e.g., a new BIA scale), estimate the offset over an overlap window (or vs a medical reference) and store adjusted values in value_norm, never in raw_value.
- **Calibration to a reference:** e.g., BIA body fat vs DEXA: linear map fitted at DEXA dates; recorded as calib_dexa_v1; requires user approval.
- **Event flags:** travel, jet lag, illness, supplement starts: kept as flags so trend models can exclude or annotate them.

## Charts
- Plot value_norm by default; show raw as faint points or on request; legend says when values are adjusted.
- Annotate events (flags) as vertical markers.

## Workout de-duplication (fingerprinting), v1 2026-12-18
The same session often lands 2–4 times (e.g., watch -> Garmin Connect -> Apple Health -> Strava; Peloton -> Apple Health and Strava; Fitbod re-importing cardio from Health). Rules:
1. Normalize all timestamps to UTC first. (Apple's full export writes a fixed offset; Health Auto Export writes local wall-clock time, so DST dates differ by 1 h until normalized.)
2. Map types to a class: ride (Cycling, Indoor Cycling, Virtual Ride, Cycling - Stationary), strength (Functional/Traditional Strength, Weight Training), cardio-other (HIIT, Mixed Cardio, Workout), walk/hike/run, yoga/mobility.
3. Cluster records whose time ranges overlap by ≥50% of the shorter one (or starts within ±3 min and durations within ±15%). Different classes overlapping (e.g., a Fitbod strength log spanning a Peloton HIIT class) are flagged as "concurrent" and reviewed rather than merged blindly.
4. One canonical record per cluster, by source priority: rides -> Garmin (power/HR) > Peloton (class name) > Strava > Fitbod import; strength -> Fitbod (sets/reps) with HR from Garmin; HIIT/classes -> Peloton (class) with HR from Garmin; yoga -> Mirror/Down Dog. Other copies get `duplicate_of = <canonical id>`; nothing is deleted.
5. Field merge: the canonical row may borrow fields from duplicates (class title, power, HR) with the source noted.

Typical audit result: when several apps share workouts, a large share of records (often 10-40%, depending on how many apps write to Apple Health) are cross-platform duplicates, and cardio hours can be inflated by double digits until they're de-duplicated. Check your own data; the share varies widely.

**Ambiguous duplicates are flagged, not merged.** If a cluster doesn't clearly meet the overlap rule (for example, two records with different activity classes, or starts 5-10 minutes apart), mark it `dedup_status = review` and keep both until the user or a later rule decides.

**Timestamps keep three fields:** UTC time, local wall-clock time, and the IANA time-zone ID (e.g., `Europe/Berlin`). This keeps travel weeks and DST changes correct and lets you re-derive either view later.

## Modeled columns (v1, 2026-12-20)
Pattern: `<metric>_raw` (source, never edited) · `<metric>_norm` (unit/time-zone/dedup normalized) · `<metric>_est_<model>` (modeled, with model version and fit date). Examples: `bf_pct_est_composite_v1` (inverse-variance blend of Navy tape, scale BIA 7-day mean, weight trend; anchored to DEXA), `waist_cm_est_photo_v1` (silhouette width calibrated to tape). Every modeled column stores model version so history can be re-fit.

## Body-fat composite spec v1.1 (2026-12-20, after Gemini review)
- Model: state-space (statsmodels) with latent fat mass, lean mass, fat drift; RTS smoother for retrospective re-fits. DEXA = anchor (bias 0, sigma ~0.5 kg fat mass; same scanner preferred).
- Correlated errors: weight, BIA, Navy tape and photo widths all react to water/glycogen. Model a shared "hydration" nuisance term (or correlated R), not independent errors.
- BIA (smart scale) bias = slow random walk, inflate variance around diet-phase changes and travel.
- Sensor variance: first differences for daily sensors (note: hydration noise is autocorrelated, so this underestimates; check lag-1..7 variogram); smoothing-spline residuals for weekly/biweekly; EM tune R after ~60 days with DEXA variance fixed.
- Energy-balance check: MacroFactor intake vs. modeled fat change is only a weak check, since MacroFactor's adaptive TDEE is itself derived from weight trend + intake (partly circular).
- LiDAR protocol update: braced A-pose, one quick orbit (~20-30 s) to limit sway "ghosting"; rigid reference object of known size in frame (e.g., yoga block).
- Mesh registration (phase 2): SMPL fit (pose vs. shape) + regularized per-vertex displacement; CPU-feasible. SMPL license is non-commercial (fine for personal use; blocker for a product). Fallback: non-rigid ICP (probreg).
