# Export guides (general, any user)

- Domain: Data and measurement. Each guide carries the date it was checked. UIs change; verify against the live app.
- No consumer platform here offers a personal API: Garmin's Health API needs commercial approval. Unofficial scrapers need the user's password; don't recommend them by default.

## Garmin Connect: full account export (checked 2026-12-17, third-party guide; not yet confirmed against Garmin's own page)
1. On the web, sign in at connect.garmin.com. Profile picture, then Account Settings (may be under Privacy or Data Management), then **Export Your Data**, then **Export Data**.
2. Garmin emails a download link. Turnaround isn't published, so request early.
3. Zip contents: activity FIT files (nested zips under `DI_CONNECT/`), activity summaries JSON, wellness JSON (sleep, stress, body battery, HRV daily summaries), profile and body measurements (scale weight and body comp), and device history. No CSV.
4. Quick partial alternative: the Activities list has an Export CSV button. It only exports rows already loaded on the page.
Source: https://www.gneta.app/blog/export-garmin-data-guide

## Apple Health: export all (checked 2026-12-17)
1. Optional first: Health app, profile picture, **Health Records**, add your provider's patient portal, so clinical records come along with the export.
2. Health app, profile picture, **Export All Health Data**. You get `export.zip` containing `export.xml` (all samples), `export_cda.xml`, workout-route GPX files, and ECG CSVs. Clinical-records content is included only when Health Records is linked. Its exact format is to be confirmed on the first real export.
Sources: https://www.aihealthexport.com/guides/apple-health-xml-format ; https://apple.com/healthcare/health-records/

## Epic MyChart portals  (checked 2026-12-17)
1. Menu, **My Medical Record** (or Health Summary), then **Download Summary**. You get a portable summary with optional password protection. Test results can also be saved as PDFs one by one.
2. Linking the portal to Apple Health Records (above) is usually less work for labs over time.
Sources: https://www.premierhealth.com/faq/how-do-i-download-a-portable-copy-of-my-health-summary- ; https://www.nm.org/patients-and-visitors/nm-mychart

## Getting files to the coach
In order of preference: (1) give the coach read access to a local folder holding the zips; (2) a cloud-drive folder the coach can read; (3) upload the zips in chat. Raw exports stay in their original formats.

## Garmin export: what actually arrives (verified 2026-12-18 on a real export)
Folder `DI_CONNECT/` with subfolders (DI-Connect-Fitness, -User, -Uploaded-Files, -Social, -GOLF, plus wellness/metrics/aggregator folders). Useful files, found by name (JSON unless noted):
- `*_userBioMetrics.json`: weight + Index scale body comp (`weight.sourceType = INDEX_SCALE`, grams), plus FTP, LTHR, VO2max history. This is the weight file; there is no separate "weight" file.
- `*_sleepData.json` (~100-day chunks): stages, sleep score (newer watches only), SpO2, respiration.
- `*_healthStatusData.json`: overnight HRV, HR, SpO2, skin temp, respiration vs. personal baseline (newer watches only).
- `UDSFile_*.json`: one row per day: steps, resting HR, stress, Body Battery, intensity minutes, calories.
- `MetricsMaxMetData_*`, `TrainingHistory_*`, `CyclingAbility_*`, `MetricsAcuteTrainingLoad_*`: VO2max, training status, cycling ability, load.
- `DI-Connect-Fitness/*_summarizedActivities.json`: all activities (power, HR, training effect); times in ms since epoch.
- `DI-Connect-Uploaded-Files/UploadedFiles_*_PartN.zip`: original FIT files (large; only needed for second-by-second analysis).
- Ignore: Social, Golf, profile images, course files.
Tips: Drive's connector can't download files over 10 MB, so unzip into Drive (or upload big zips in chat). Wrist SpO2 lows and Garmin's VO2max/LTHR estimates need sanity checks against lab or field tests.

## Amazon order history (checked 2026-12-18)
- Amazon retired the old Order History Reports tool. Use Account & Lists > Account > Data and privacy > Request your data (working URL confirmed by a user 2026-12-18: https://www.amazon.com/privacy-center/data-requests/preview.html ; the older /hz/privacy-central/ URL is dead). Select only "Your Orders" (not "all", which is slower and fails more often). Amazon emails a time-limited link, usually within 1–3 days.
- Contents: a ZIP with `Your Orders/Order History.csv`, one row per line item (product, date, price, status, shipping), back to the first order. Source: https://takeoutday.org/guides/how-to-download-amazon-data
- Privacy: the CSV includes shipping/billing addresses and payment type. On import, keep only date, product name, quantity and price; drop the address and payment columns.
- Coach use: build an owned-gear inventory (fitness, kitchen, sleep, health devices) so suggestions skip what's already owned.
