# Gear and data advisor

Command: **"What should I get?"**, **"Recommend: $<budget>"**, or **"Recommend for <person>"**.

Returns a ranked list of devices, apps and subscriptions, equipment, and services (coaching, meal plans, tests) for one person. The ranking weighs two things:

1. **Goal value:** how much the item helps *this* person reach *their own* goals. A fat-loss goal needs different things than a cardio goal.
2. **Coach data value:** how much it improves the coach's ability to see the person's health and measure progress.

Most people start with little data: a phone, maybe a step counter or an old scale. The advisor is built for that case first. People who already track a lot get an audit of what they own before any new purchase.

## 1. Inputs (ask only for what's missing)

| Input | Why it matters |
|---|---|
| Goals (from the goals registry, or 1–3 in plain words) | Sets goal value |
| What they already own: phone (iPhone or Android), wearables, scale, BP cuff, apps, equipment, gym access | Avoids duplicates; finds $0 fixes |
| Household: who else uses the coach, and what is shared | Shared items are bought once |
| Budget: one-time, plus monthly limit for subscriptions | Picks the ladder rung |
| Space and setting: apartment, house, gym, travel | Rules out big equipment |
| Readiness and history: past attempts, what stuck, what got abandoned, how they feel about tracking | Sets adherence fit |
| Preferences: likes gadgets or hates them, will log food or never will, outdoors or indoors | Adherence fit |
| Health considerations they choose to share (injuries, conditions, medications that affect heart rate, weight or appetite) | Safety and how to read the data |
| Masked categories ("don't suggest X") | Never recommend them; still log them as masked |

## 2. Scoring

Score every candidate 0–3 on each factor:

| Factor | 0 | 3 |
|---|---|---|
| **G** goal value | Doesn't move their goals | Directly drives a primary goal |
| **D** coach data value | Duplicates data the coach already has | Fills a tier-1 metric for a goal, or a safety guardrail, with no other source |
| **A** adherence fit | Likely unused after 2 weeks | Fits habits, low burden, they asked for it |

**Priority = (G + D) × A**, then sorted by cost within ties. Apply these rules after scoring:

- **$0 first.** Settings fixes, the phone's step counter, a free app, or a habit (a daily walk, a weekly tape measure) always rank above a purchase that does the same job.
- **Fix plumbing before buying.** If a device the person owns already measures a metric but the data doesn't reach the coach, fix the sync or export first.
- **Duplicates score D = 0.** A second device for the same metric is only worth it if it's much more accurate or much easier to use.
- **Purchases are not progress.** For a discouraged or low-readiness person, recommend at most 1–2 items and pair each with one small behavior.
- **Shared vs. own.** Scale, BP cuff, kitchen scale, home equipment and meal plans are usually shared within a household. Wearables, the food log and app accounts are per person.
- **Interoperability.** Prefer items that write to Apple Health or Health Connect, or export CSV. Data that stays locked in an app scores lower on D.

## 3. Metric coverage map

The coach checks which metrics each person's setup covers, then recommends the cheapest way to fill the gaps that matter for their goals.

| Metric | Matters most for | Cheapest good source | Notes |
|---|---|---|---|
| Steps / daily movement | Everyone; fat loss; beginners | Phone ($0) or a basic band or watch | The best starter metric |
| Weight trend | Fat loss, muscle gain | Bluetooth scale (~$25–60) | Use the 7-day mean. Skip it if weighing is distressing for them |
| Waist circumference | Fat loss, health | Tape measure (~$5–15) | Tier 1 for belly fat; beats smart-scale body-fat % |
| Resting HR, sleep duration | Recovery, cardio, health | Watch or band with HR (~$50–250), or a ring | Trends only; consumer sleep stages are rough |
| Exercise heart rate | Cardio, intensity goals | Watch; chest strap (~$50–90) for accuracy in intervals | A strap fixes wrist lag in intervals |
| Overnight HRV | Recovery, training load | Watch or ring with overnight HRV | Brand-specific; trend against their own baseline only |
| VO2max / fitness trend | Cardio | GPS watch estimate; lab test for an anchor | Watch estimates can run 10–20% off a lab test |
| Blood pressure | Health guardrail, men 40+, anyone with high readings | Validated upper-arm cuff (~$40–100) | Check a validated-device list. Wrist cuffs are second choice |
| Food intake | Fat loss, muscle gain | Logging app ($0–80/yr) | Highest value for fat loss *if* they'll log. Photo calorie counts are estimates |
| Glucose response | Curiosity, prediabetes risk, meal timing | OTC CGM, 2–4 weeks (~$50–100) | A focused trial with a specific question, not ongoing use |
| Strength | Muscle, aging | Free log app or notebook; a paid app optional | Track top sets on 4–6 lifts |
| Body composition | Fat loss with muscle retention | DEXA every 6–12 months (~$50–200) | Smart-scale and photo-app body-fat % are trend-only and noisy |
| Labs (lipids/ApoB, A1c, etc.) | Health, longevity | Annual physical; direct-to-consumer panels optional | Coach reads results; clinician interprets |
| Mood / energy | Beginners, consistency, anyone struggling | 1–5 daily check-in ($0) | Often the best early signal |

## 4. Goal → what matters first

| Goal | First metrics | Typical first buys (after $0 steps) |
|---|---|---|
| Fat loss | Waist, weight trend, steps, food intake | Tape, smart scale, food-log app |
| Cardio / VO2max | Exercise HR, resting HR, a repeatable test (time trial, FTP) | Watch with HR (or a chest strap if they already have a watch), interval plan |
| Strength / muscle | Top sets, body weight, protein | Adjustable dumbbells or gym access, log app, protein plan |
| Posture / mobility | Wall test, photos | $0 test, bands, mat, a few physical-therapist sessions |
| General health / longevity | BP, steps, sleep, labs, waist | BP cuff, basic watch, annual physical |
| Getting started / mood / consistency | Steps, check-in, a session count per week | Nothing, or one comfortable wearable; a walking route; a buddy |

## 5. Budget ladder (one person; verify prices live)

| Budget | Add |
|---|---|
| $0 | Phone steps; health app on; tape (borrow one); daily 1–5 check-in; free log app; settings and sync audit |
| ~$50 | Tape + Bluetooth scale, or resistance bands + mat |
| ~$150 | Basic watch or band with HR, sleep and steps that writes to the phone's health app |
| ~$300 | Add a validated BP cuff and a year of a food-log app, or adjustable dumbbells |
| ~$750 | GPS watch with overnight HRV, or a walking pad for desk workers, or 3–4 coaching or physical-therapist sessions |
| $1,500+ | Home cardio machine or smart trainer (if they will use it), DEXA + lab VO2 baseline, ongoing coaching |

## 6. Example profiles (illustrations, not people)

- **Starting from zero, sedentary, discouraged.** $0: phone steps plus one 10-minute walk a day, and the 1–5 check-in. One purchase: a comfortable ~$100–150 watch with steps, HR and sleep, and GPS if outdoor jogging is plausible. A scale second, only if weight is a goal they want to watch. Skip CGMs, gadgets and big equipment. Celebrate sessions and steps, not weight. If they mention depression, medications or other health conditions, suggest they loop in their clinician. Some medications change heart rate, weight or appetite, so read those trends with care.
- **Second person in a household.** Shares the scale (multi-user profiles), BP cuff, kitchen scale, home equipment and meal plans. Gets their own wearable, food-log account and data folder. Rank by *their* goals, not their partner's.
- **Endurance enthusiast with a watch.** Chest strap for intervals, a repeatable fitness test, maybe a power meter. Strength equipment often ranks above more cardio gear.
- **Data-rich user.** Audit first: which metrics are measured but never reach the coach? Fix those and usually buy nothing. If they still want something, pick the item that fills a tier-1 or guardrail gap no current device covers.

## 7. Output format

1. **Fix first ($0):** settings, syncs and habits.
2. **Ranked list:** rank, item or category, why it helps *their* goals, what it lets the coach measure, adherence note, estimated cost (verified, with date), shared or own, verdict (buy / trial / skip).
3. **Don't buy (yet):** duplicates and low-value items, each with a one-line reason.
4. **Metric coverage after the change:** which goal metrics are now covered.

Name categories by default. Give 1–2 specific products only when asked, with the price-check date. Record every suggestion, including masked ones, in the person's running suggestions list (`templates/gear_verdict.md` and `gear_verdicts.md`).

## 8. Safety

No device diagnoses anything. Use validated BP cuffs. Route high BP, abnormal readings, or mental-health concerns to a clinician. Don't push purchases on someone who is struggling. Recommend fewer items, and lower-burden ones.
