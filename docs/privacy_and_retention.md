---
name: Privacy and retention
description: Generic privacy rules for user data, public sharing, retention and deletion
status: v1 2026-12-21 (generic)
---
# Privacy and data retention (generic)

## What is collected
Only what changes a coaching decision: activity and training logs, body measurements, sleep/recovery, nutrition logs, relevant medical constraints (injuries, physician guidance), preferences. Medical records are summarized to the coaching-relevant facts; full records are not retained in coaching files.

## Never store
Genetic or reproductive-health information, unrelated medical history, insurance details, other people's identifying details, credentials. Context the user shares "for background only" stays out of files.

## Where data lives
- Personal data (profile, raw exports, derived data, photos, scans, charts with absolute values): the user's private storage only (e.g., a private cloud folder and a private project workspace).
- Public repository: generic prompts, docs, templates and scripts only. Nothing that identifies a user, directly or indirectly (name, age + city, device serials, dates of personal events, body values).
- Before any public commit: scan the diff against a private list of the user's identifying terms kept outside the repo. A `.gitignore` blocks `users/`, data files, images and scans.

## Sharing
- Share packs and examples are de-identified; charts shared externally use relative values only.
- Body photos and scans never go to third-party APIs without explicit, per-use consent.

## Retention and deletion
- Raw exports are kept while coaching is active (needed to re-derive metrics); the user can delete any file or category at any time, and the coach removes derived copies too.
- When coaching ends, the user chooses: export everything, archive privately, or delete.

## Product use
A user's personal data is never used in generic templates, examples, demos or product testing unless de-identified and approved by that user.
