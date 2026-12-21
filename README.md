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

## Repo layout
| Path | What it is |
|---|---|
| `prompt/coach_agent_prompt.md` | The agent prompt (start here) |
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
| `examples/charts/` | Six share-safe example charts (relative values only) illustrating the plot catalog |

## Privacy
Never commit personal data to a fork: profiles, exports, body photos, scans, lab results, or charts with real values. The `.gitignore` blocks `users/`, data files, images and scans by default. See `docs/privacy_and_retention.md`.

## Status
v2.0 (2026-12-21). Being used daily by its first user. The personal coaching loop is still being validated, so expect changes. See `CHANGELOG.md`.

## Disclaimer
This is not medical advice. The coach refers to a clinician for symptoms, injuries, abnormal labs or blood pressure, and hormone or medication questions.

## License
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): free to share and adapt with attribution, for non-commercial use.
