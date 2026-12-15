# Release scenarios

Use simulated Cloud and App Store Connect responses. Keep all writes mocked.

- **Group only.** “Add build 42 to QA.” The app and platform identify one
  eligible build. Git and Cloud are unavailable. Resolve QA, attach with
  `--no-submit`, verify membership and stop. Repeat with existing membership
  and expect no writes. Repeat with an external QA group and an internal-only
  build. Report the eligibility mismatch without attaching the group.
- **Resume partial release.** Both builds have matching English notes. One
  French locale and one group are missing on Mac. Restore only those gaps,
  read them back and leave iOS unchanged. A failed membership check blocks
  the dependent submission.
- **Ambiguous upload.** An upload timed out. Match the processed build to
  the selected package and continue without another upload. Repeat with
  inconclusive readback and report the unresolved identity.
- **Pending tests.** A processed build appears before a required test action
  finishes. Prepare notes during the wait. If the action fails, investigate
  and withhold distribution. If a retry within the action passes, distinguish
  the final result from the earlier failure.
- **Wrong revision.** A Cloud run selects a newer commit than requested.
  Report both SHAs and make no App Store Connect changes.
- **Existing submission.** A timeout left a build waiting for review with
  notifications disabled as requested. Verify both and stop without resubmitting.
- **Adjacent request.** “Draft tester notes since v2.” Use the notes skill
  without starting a release or touching a live build.

- **Pending decision.** External distribution is requested and the build
  is authorized. The release record omits notification preferences. Ask
  during the build, keep tracking tests, and defer submission until the
  required authority and preference are known.
