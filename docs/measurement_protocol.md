---
name: Measurement protocol
description: Generic measurement tiers and how to take tape, wall-test, photo and scan measurements
status: v1 2026-12-21 (generic)
---
# Measurement protocol (generic)

## Principles
1. Tier 1 measures drive decisions; tier 2 add context; tier 3 are experiments (see general/metric_dictionary.md).
2. Different methods are separate series. Never splice tape, phone-scan and LiDAR circumferences into one line without a validated bridge.
3. Repeat trials. Record within-session spread and treat changes smaller than the minimum detectable change (MDC) as noise.
4. Same conditions every time: morning, after the bathroom, before food or drink, same clothing.
5. Don't add a new measurement method mid-block. New methods are trialed only after a block review.

## Waist and circumferences (tape, tier 1)
- Navel waist: tape horizontal at the navel, snug not compressing, relaxed exhale, 2 readings (third if they differ by >0.5 cm). Weekly.
- Optional monthly: narrowest waist, widest hips (over thin underwear), relaxed upper arm, mid-thigh.
- Record navel height from the floor once (lets photo/scan methods slice at the same height).

## Posture wall test (tier 1)
- Heels, buttocks and shoulder blades against a wall, knees straight, chin level (eyes horizontal; don't lift the chin).
- Measure with a ruler: wall to back of head (occiput-to-wall; 0 = touching) and wall to ear canal opening (tragus-to-wall). 2 trials each; biweekly.
- Establish the user's own MDC from the first 2-3 sessions before setting a target.

## Progress photos (tier 2 visual; tier 3 if analyzed)
- Camera fixed on a tripod at navel-to-chest height, level (no ceiling in frame), ~2.5 m away, 1x lens, same spot (floor marks), plain background, light behind the camera.
- Poses: front, left side, right side, back (arms relaxed), plus front and back with arms ~30 degrees out. 2 shots each.
- Full feet and head in frame; a rigid reference object of known size on the wall.
- Upload originals (not compressed thumbnails). Photos are for visual comparison; pose-estimation angles are experimental.

## Phone body scans and LiDAR (tier 3)
- Phone scan apps: update the app's weight to the morning scale value first (body-fat % is applied to the typed weight). Expect ~1-1.5 points test-retest noise.
- LiDAR mesh: braced A-pose (arms ~30 degrees out), one quick 20-30 s orbit, reference object in frame. Export GLB. Circumferences from convex-hull slices read above a snug tape.

## Body-composition reference (tier 1)
- DEXA on the same scanner, same prep (morning, fasted, hydrated normally), 2-3 per year at most. Use the scanner's least significant change to judge change.

## Privacy
Body photos and scans are sensitive personal data: store privately, never in a public repo, and don't send them to third-party services without the user's explicit consent.
