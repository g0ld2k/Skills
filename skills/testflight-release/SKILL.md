---
name: testflight-release
description: Build, upload, distribute or resume a TestFlight release. Update notes on an existing build, assign tester groups or submit for Beta App Review. Use testflight-notes for drafting copy alone.
license: MIT
---

# TestFlight release

Follow the app's release guidance. [Identify the app](references/operations.md#identify-the-app), bundle
ID, platforms and requested operations. Run only the applicable steps below.
Use Ascot for Cloud and Helm for App Store Connect. Keep build, upload,
notes, assignment, review submission and notification permissions separate.
For external distribution, check the request and approved release record
early for review authority and notification preference. Surface missing
decisions while authorized build work proceeds. Hold only dependent actions.

## Select the build

- **New build or upload.** Follow [build and upload](references/operations.md#build-and-upload).
  Record the Cloud run ID and number when applicable.
- **Resume.** Locate the recorded run or build using the release record, run ID or build number. Read back the state of each
  requested operation per platform before retrying. After an uncertain start
  or upload, reconcile runs and builds first. If the outcome remains unknown,
  report it and preserve the identifiers for recovery.
- **Existing build.** Use [build lookup](references/operations.md#finish-an-existing-build).
  Match app, platform, marketing version, build number and build ID before
  writing. Check processing, expiration and audience. Verify source provenance
  for notes or a specified ref. Group assignment alone needs no Git history,
  Cloud workflow lookup or notes baseline.

Before writing to a build, apply the existing-build checks above. For a new
or resumed Cloud run, compare its source SHA with the pinned release SHA.
Withhold App Store Connect changes until they match. Report both values
on mismatch. Track the archive and required test actions to
completion even if the build has processed. Prepare requested notes in
parallel. Hold distribution until required actions pass. Investigate failures,
distinguishing failed attempts from the final action result. Retry a confirmed
transient failure only if a fresh build is authorized. Report recurring failures.

## Complete requested operations

Use [Helm commands and readbacks](references/operations.md#finish-an-existing-build).
For a combined release, verify requested notes before assigning groups and
reconcile group results before submission.

- **Notes.** Resolve the [baseline per platform](references/operations.md#establish-the-notes-baseline).
  Run `testflight-notes` through the verified source SHA. For a confirmed first
  beta without an explicit range, use its history fallback. Save the exact
  copy and range locally. Use requested locales or the app's established
  locale. Write only missing or differing values and read back each locale.
- **Groups.** Resolve the requested audience and attach only missing groups
  with `--no-submit` because Helm can submit automatically. Verify each
  membership against the platform build ID and reconcile partial failures.
  Preserve unrelated assignments.
- **Review.** Confirm submission authority and the automatic notification
  choice from the request or approved release record. Check for pending review, active review or testing before submitting.
  Verify the resulting review state and notification setting. Submission can
  be complete while Apple's decision remains pending.

Report verified results and blockers for each requested platform and operation.
Include applicable app, run and build IDs, build numbers, source and baseline,
notes, memberships, review state and notification setting so work can resume.

When changing release behavior, use the [validation scenarios](references/validation-scenarios.md).
