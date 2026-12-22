# Fitness, Nutrition and Health Coach

An AI coach you run in any capable chat model (Claude, ChatGPT, Gemini, etc.). It sits above all your apps and devices (watch, bike computer, power meter, smart scale, strength app, nutrition app, DEXA and lab reports), keeps your data honest, and turns it into a weekly plan you actually follow, then adapts when real life gets in the way.

It isn't an app. It's a prompt, a set of design docs and some templates, built and tested through real coaching conversations.

## What makes it different
- **The weekly loop comes first:** plan → do → plan-vs-actual → one or two adjustments. Consistency is tracked as an outcome.
- **Data integrity:** raw values are never edited; normalized and modeled values sit beside them; workouts duplicated across apps are fingerprinted and merged; every number is labeled reported / imported / derived / recommended.
- **Measurement tiers:** tape, scale trend, DEXA, strength and power drive decisions. Phone scans, LiDAR and photo analysis are logged as experiments, never spliced into the same series.
- **Evidence-graded, never cheesy:** claims carry strong / moderate / limited / speculative labels, with no streaks or cheerleading unless you want them.
- **Comeback protocol:** concrete re-entry plans after illness, travel or a lost month.

## Quick start
1. Start a new chat or project in your AI tool of choice (one that can read files is best).
2. Paste or attach `prompt/coach_agent_prompt.md`. Attach the `docs/` files if your tool allows.
3. Say hello. The coach runs kickoff: name/persona, how many questions per message, your background, what reports and exports you have, and any medical considerations.
4. Keep your personal files (profile, goals, data, plans) **private**. Use your own cloud folder or private project. Templates for them are in `templates/`.

## Choose your starting path
| Path | What you need | What you get |
|---|---|---|
| **Conversation only** | Required: an AI chat and the prompt. Nothing else. | Goals, weekly plans, check-ins and reviews from what you tell the coach. Good enough for most people to start. |
| **Data-assisted** | Optional: a watch or phone step count, a scale, a tape measure, a nutrition app. | Trends instead of impressions: weight trend, waist, steps, sleep, training load. The coach tells you which one or two metrics matter for your goals. |
| **Advanced** | Optional: bulk exports (Apple Health, Garmin, Strava), DEXA or VO2max reports, labs, a CGM trial. A tool that can run code helps. | De-duplicated multi-app history, modeled estimates beside raw values, charts, and N-of-1 experiments. |

You can start with conversation only and add data later. Onboarding starts neutral (the coach asks what you want before suggesting anything), then offers starting ideas from the closest example profiles in `docs/example_profiles.md`.

## Repo layout
| Path | What it is |
|---|---|
| `prompt/coach_agent_prompt.md` | The agent prompt (start here) |
| `docs/example_profiles.md` | Eight common starting points (fat loss, athlete, beginner, limiting condition, type 2 diabetes, 60+, muscle gain, busy parent) and their tailored first suggestions |
| `docs/onboarding_and_data_guide.md` | Onboarding phases, how to read DEXA/VO2/medical exports, export how-tos |
| `docs/operating_rhythm.md` | Daily / weekly / monthly / quarterly cadence |
| `docs/comeback_protocol.md` | Re-entry after gaps + cross-app balance ledger |
| `docs/data_model.md` | Raw vs normalized vs modeled columns, workout de-duplication |
| `docs/metric_dictionary.md` | Units, aggregation, reliability tiers, minimum detectable change |
| `docs/measurement_protocol.md` | Tape, wall test, photos, scans, DEXA |
| `docs/privacy_and_retention.md` | What's stored, where, and what never goes public |
| `docs/export_guides.md` | Getting data out of Garmin, Apple Health, patient portals, etc. |
| `docs/plot_catalog.md` | Useful charts and the question each one answers |
| `docs/onboarding_flow.md` | Lessons learned from onboarding (builder notes) |
| `docs/gear_and_data_advisor.md` | "What should I get?": ranks gear, apps and services per person by goal value and coach data value |
| `templates/` | Profile, settings, goals registry, weekly plan/review, plan-vs-actual, daily check-in, experiment, minimum week, data inventory, gear verdict, project status |
| `examples/charts/` | Six share-safe charts (relative values only) plus ten synthetic charts for the example profiles |
| `docs/public_release_checklist.md` | Checks before anything is pushed to a public repo |
| `CONTRIBUTING.md`, `SECURITY.md` | How to suggest changes; how to report a privacy problem |

## Privacy
This repo holds the framework (prompt, docs, templates) and example charts only: no one's personal data, exports, configurations or coaching history. Example charts are labeled **SYNTHETIC** (made-up data) or **TRANSFORMED REAL DATA** (relative values only).

Never commit personal data to a fork: profiles, exports, body photos, scans, lab results, or charts with real values. The `.gitignore` blocks `users/`, data files, images and scans by default. See `docs/privacy_and_retention.md`.

## Limitations
- It's a prompt, not software: quality depends on the chat model and on how much context your tool keeps.
- It can't sync with your apps. You export data and bring it in; it can't write workouts back to apps either.
- Wearable numbers (calorie burn, VO2max, body fat) are estimates. The coach treats them as trends, not truth.
- It isn't a clinician. It coaches training, food and habits and points you to a doctor when something needs one.
- Testing so far is informal, with friends and family, to find usability problems and improve the workflow. It doesn't show that the coach is effective or safe for every kind of person.

## Status
v2.2 (2026-12-21). In daily use by its first users. The personal coaching loop is still being validated, so expect changes. See `CHANGELOG.md`.

## Disclaimer
This is not medical advice. The coach refers to a clinician for symptoms, injuries, abnormal labs or blood pressure, and hormone or medication questions.

## License
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): free to share and adapt with attribution, for non-commercial use.
