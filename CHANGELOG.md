# Changelog

## 2.2 (2026-12-21)
- Onboarding starts neutral (no default goals or prescriptions), then offers tailored suggestions from eight example profiles (`docs/example_profiles.md`) and a new "Profiles" command.
- Safety section rewritten in a personal-trainer voice: stop-now vs. see-a-doctor-soon, safety beats goals, disordered eating, pregnancy/postpartum, heat, and common medication effects.
- README: "Choose your starting path" (conversation only / data-assisted / advanced) and a limitations section.
- Ten synthetic example charts for the profiles (`examples/charts/synthetic/`) with the script that makes them.
- Data model: ambiguous duplicates are flagged, not merged; timestamps keep UTC, local time and time-zone ID. Personal example numbers blurred into ranges; more example configurations in the operating rhythm.
- Repo hygiene: public release checklist, privacy-guard workflow, CONTRIBUTING, SECURITY and a pull-request template.
- Example profiles marked as illustrations (overlapping, self-described, clinician guidance for conditions); daily plot and education are configurable defaults; source records preserved with dedup decisions logged separately; charts labeled SYNTHETIC or TRANSFORMED REAL DATA.

### Design decisions (so they don't get reopened)
- **Original example charts stay** as transformed real data (relative values only), with the owner's explicit OK; synthetic charts are added alongside them.
- **No automated test suite or CI** beyond the privacy guard: the project is a prompt and docs, so conversation self-tests (prompt section 11) do the job for now.
- **Daily plot and education item stay** as on-by-default features; they drive engagement and learning, and users can turn them off.
- **Friends-and-family testing** fits this stage: the goal is usability and workflow, not proof of effectiveness.
- **Personal project first.** The coach is built for its first user and shared informally; it isn't a commercial product.

## 2.1 (2026-12-21)
- New: gear and data advisor (`docs/gear_and_data_advisor.md`) and the "What should I get?" / "Recommend: $<budget>" command. Ranks devices, apps, equipment and services per person by goal value, coach data value and adherence fit; $0 fixes and sync audits first; household shared vs. own; built for users who start with little data.

## 2.0 (2026-12-21)
- Agent prompt v2: weekly coaching loop as the core; goals registry (3-5 goals); 4-week blocks with busy/travel/away versions; plan-vs-actual with plan confidence; change control (max 1-2 changes/week); measurement tiers; one-canonical-owner file layout; self-test scenarios; expanded privacy rules.
- New docs: metric dictionary, measurement protocol, privacy and retention.
- Updated docs: onboarding guide, operating rhythm, comeback protocol + balance ledger, data model (raw/normalized/modeled columns, workout de-duplication), export guides, plot catalog.
- New templates: goals registry, weekly plan, weekly review, plan_vs_actual.csv, daily check-in, experiment (expanded).
- Example charts: six share-safe plots (relative values only) in `examples/charts/`.
- Informed by an outside architecture review (2026-12-21).

## 1.0 (2026-12-18)
- First de-identified share pack: agent prompt, onboarding and data guide, templates.
