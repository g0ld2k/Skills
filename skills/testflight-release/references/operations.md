# Release operations

## Identify the app

- `helm-asc apps list --agent` identifies App Store Connect apps and bundle IDs. Match the requested app and bundle ID before selecting any builds.

## Build and upload

For a source build, fetch the requested branch and pin its full SHA. Use the app's release
workflow. For local builds use a clean checkout at that SHA and follow the
repository's archive, signing, export and verification instructions. For a
signed upload, verify the package's app, version, build number, platforms
and source provenance before using Helm.

- For Cloud, `ascot list-apps` identifies products. Cloud may use a former display name and omit the bundle ID. Verify the project identity. The product ID differs from the App Store Connect app ID.
- `ascot list-workflows --app-id <ci-product-id>` lists workflows. Check the intended workflow's platforms, archive actions, and distribution audience against repository guidance or Cloud configuration and evidence. A workflow name alone cannot establish external eligibility.
- `ascot list-build-runs --workflow-id <workflow-id>` lists recent runs. `ascot get-build-run --build-run-id <run-id>` returns the source SHA and can supply the source branch or tag ID. Confirm the reference belongs to the same repository and intended branch. Start with `ascot start-build --workflow-id <workflow-id> --source-branch-or-tag-id <source-ref-id>` when the ref ID has been verified. If the workflow's default source is verified as the intended ref, the optional ref argument can be omitted.
- Monitor with `ascot get-build-run` and `ascot list-build-actions --build-run-id <run-id>`. Inspect `list-build-issues` and `list-test-results` by action ID when checking whether tests executed or why an action failed.
- For a signed package, inspect `helm-asc apps <app-id> builds upload --help` and follow the Helm skill for its upload inbox and processing wait. Verify the resulting platform and build identity before distribution.

## Establish the notes baseline

Choose separately for each platform. Honor an explicit baseline first.
For a replacement build, reuse the recorded baseline when requested.
Otherwise find the most recent build that reached external testing and
has substantive tester notes. Look past newer uploads, eligible but
undistributed builds and empty localizations. If a material ambiguity
remains, ask for the build or commit before publishing notes.

- Use `helm-asc apps <app-id> testFlightGroups --agent` and `helm-asc testFlightGroup <group-id> builds --agent` to find external group history. Include expired builds for historical notes and paginate where necessary. Confirm historical external distribution through the recorded release if current group relationships no longer show it.
- Use a client that can read the [beta build localizations endpoint](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-builds-_id_-betabuildlocalizations). If the installed Helm CLI cannot read notes, run the [read-only notes helper](../scripts/read-beta-notes.swift) with `swift <skill-dir>/scripts/read-beta-notes.swift <build-id> [<build-id> ...]` with the existing App Store Connect team credentials used by Ascot. It reads `ASC_ISSUER_ID`, `ASC_KEY_ID`, and `ASC_PRIVATE_KEY_PATH`. Treat missing access as missing evidence. The helper also verifies what was saved after an update. Compare by build ID and locale, normalizing only trailing line endings if necessary.
- Use `ascot list-build-runs` and `ascot get-build-run` to find the commit for a known Cloud build. For another build system, use its archive or release record. Verify the notes baseline is an ancestor of the release SHA before using a Git range.

## Finish an existing build

For group changes, discover this app's groups with Helm and resolve named
groups or aliases and check each group's actual audience. “All groups” means all current groups within the requested
audience. Check external eligibility before assigning external groups.

- `helm-asc apps <app-id> builds --platform <platform> --version <version> --number <number> --agent` resolves a build ID. Check processing, expiration, and audience. Resolve every requested platform independently.
- `helm-asc build <build-id> update --locale <locale> --whats-new <text> --agent` saves one locale. Pass multiline text as a single argument from the exact notes file. Read back before attaching groups.
- `helm-asc build <build-id> attach --groups <comma-separated-ids> --no-submit --agent` adds missing group assignments. Read `testFlightGroup <group-id> builds` to verify. A group configured for automatic access can already include the build.
- `helm-asc build <build-id> submit-for-review --auto-notify true --agent` submits and enables automatic notifications when both are authorized. Pass `false` when the user has chosen to suppress automatic notifications. If submission already exists or an attempt had an uncertain response, check current build and review state before retrying. Read the [build beta detail](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-buildbetadetails) when notification settings require independent verification.
