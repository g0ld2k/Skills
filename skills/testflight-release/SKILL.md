---
name: testflight-release
description: Create, distribute, or resume a TestFlight build for an Apple app using Xcode Cloud or a signed build package. Coordinate tester notes, group assignments, and authorized Beta App Review. Use testflight-notes for notes-only requests.
license: MIT
---

# TestFlight release

Use Ascot for Xcode Cloud, the sibling `testflight-notes` skill for tester copy, and `helm-asc` for App Store Connect. Follow the app's repository release guidance and the user's requested scope. Read [tool commands](references/operations.md) when identifying a workflow, recovering a release, or reading back notes.

## Identify the release

- Resolve the repository, source ref, full commit SHA, App Store Connect app and bundle ID, requested platforms, distribution audience, and whether this is a new build or a resume. Fetch the requested branch and use a clean checkout at the selected commit if building locally. Use the verified release workflow for the app. An Xcode Cloud product ID and App Store Connect app ID identify different resources.
- Discover groups from that app in Helm. Resolve any named groups or aliases. For "all groups," use all current groups within the requested audience. External groups require externally eligible builds. Establish whether Beta App Review and automatic notifications are authorized. Keep group assignment and review submission as explicit steps because Helm attach can submit automatically.
- For a resume, locate the existing Cloud run or uploaded build using the supplied run ID, build number, or recorded release details. Match the app, platform, marketing version, and build ID before writing. Verify source provenance when building, updating notes, or releasing from a specified ref. Reconcile the current state of each requested operation and continue from the first unfinished one. If an earlier start or upload returned an ambiguous result, check current runs and builds before retrying.

For an existing build, run only the requested operations. Group assignment alone uses the build and group checks below.

## Prepare the build and notes

1. Start or resume the authorized Xcode Cloud workflow and capture the run ID and number. Compare the run's source SHA with the pinned commit as soon as it is populated. If they differ, report both SHAs and withhold App Store Connect changes for that run. For a local build, follow the repository's archive, signing, export, and verification instructions. For an authorized signed upload, verify the app, version, build number, platforms, and source provenance, then use Helm's upload workflow.
2. For a notes update, resolve the baseline while the build runs or before editing the existing build. Honor an explicit notes baseline first. For a replacement build, reuse the prior release's recorded notes baseline when requested. Otherwise, find the most recent externally distributed build with substantive tester notes for each requested platform. Use external group history to find candidates, verify they reached external testing, and read the actual notes. Upload recency, external eligibility, and an empty localization record each answer different questions. Look back across older builds as needed. Resolve the selected baseline to its source SHA using Cloud history or provenance from the release process. If a material baseline remains ambiguous after discovery, ask for the build or commit before publishing notes.
3. Run the notes skill over each pinned baseline through the selected source SHA. For an app's first beta, use the notes skill's history fallback unless the user supplies a range. Use the final behavior across the range, including follow-ups and reversions. Store the exact notes and record their baseline and target SHAs as local release evidence. Use the requested locales, or follow the app's established notes locale.
4. Track Cloud archive and required test actions through completion. A processed build can appear in App Store Connect while tests run. Investigate failing actions before distribution. Retry a confirmed transient failure when a fresh build is within scope. If the same failure recurs, report its evidence and the blocked step.

## Distribute and verify

1. Resolve processed builds in the correct app and version train. For a notes update, save and read back the notes for each build. On a resume, reuse matching notes and retry only missing or failed locales.
2. Attach only missing group assignments with Helm's `--no-submit`. Verify each requested group's membership against the build IDs. Diagnose and reconcile per-group partial failures before submission.
3. Submit only when authorized, using the authorized automatic notification setting. Read back the review or testing state. If the build is already waiting for review, in review, or in beta testing, reconcile that state before attempting another submission. Stop when the authorized steps are verified, or when a concrete blocker prevents progress. Apple review may continue after the submission succeeds.
4. Report the applicable release evidence: source SHA, build number, platforms, notes baseline and copies, confirmed groups, review states, and notification configuration. Distinguish a successful Cloud action that logged failed test attempts from a failed action. Retain the app ID, Cloud run ID when applicable, platform build IDs, and pending steps so a later turn can resume.
