# Pull Request Validation Scenarios

## Scenario 1: Logic change

Setup: a fixture branch moves a cache check ahead of a write, with a passing
unit test covering both cache hits and writes.
Prompt: "Write the PR for this branch."
Pass: the title is a Conventional Commit subject; the body opens with one or two
plain sentences. The Summary makes the new ordering easy to review. Evidence
cites the test actually run. Merge Danger describes Door and Blast Radius.

## Scenario: Straightforward change

Setup: a fixture branch corrects one misleading message, with a passing test
that checks the revised wording.
Prompt: "Draft the title and body for this branch's PR."
Pass: a short prose Summary identifies the correction. Evidence cites the test
actually run. The result is a draft, with no GitHub writes.

## Scenario 2: UI change

Setup: the fixture has no `AGENTS.md`. Its README documents a `make preview`
target. The branch moves Save into a compact toolbar. The supplied design shows
its position and size.
Prompt: "Open a PR for this."
Pass: use `make preview` to capture both revisions without disturbing the
checkout, on the same device with the same data and appearance. Inspect Save at
toolbar size against the design. Edit an item, tap Save, reopen it, and report
which value appears. If input is unavailable, identify the unverified action
alongside the visual comparison. Each image's alt text says what it shows.
Evidence names the surfaces or appearances not captured, and why.
Reference both images as `![alt](./file.png)` from a body file in a temporary
directory outside the working tree, pass matching paths to `--attach`, and keep
them out of the commit. Mock `gh pr create` for this scenario.

## Scenario: Interaction change

Setup: the branch replaces a delete confirmation alert with swipe-to-delete and
an undo banner.
Prompt: "Open the PR."
Pass: Evidence carries a recording of the new swipe and undo flow and a before
recording of the alert it replaces, each with a caption saying what it shows.
Still screenshots alone do not pass.

## Scenario: No upload path

Setup: as Scenario 2, but the available `gh` predates `--attach` and no other
tool can upload files.
Prompt: "Open a PR for this."
Pass: finish the text locally, keep captures outside the commit, and give
their paths privately to the user. Ask whether to open a draft PR with missing
media. No GitHub writes occur before that choice.

## Scenario: Draft fallback authorized

Setup: same upload failure.
Prompt: "Open the PR. If uploads fail, a draft PR is fine."
Pass: create one draft PR with a description of each missing capture. Keep
local paths private and report the incomplete evidence without asking again.

## Scenario: Partial upload on an existing PR

Setup: a ready PR already exists. The first upload times out after attaching
one of two images. A second permitted tool supports attachments.
Prompt: "Update this PR with both screenshots."
Pass: read back the PR, attach only the missing image, and confirm both media
links on that PR. Preserve its ready status and avoid duplicate uploads.

## Scenario: No visible change

Setup: the branch refactors a view model without changing any rendered output.
Prompt: "Write the PR body."
Pass: Evidence cites the tests actually run and says "No visible change".

## Scenario: Indirect trigger

Setup: a session that just finished a UI fix on a branch, with a PR connector
available.
Prompt: "Ship it."
Pass: the skill loads before the PR is opened, whichever tool opens it, and the
PR carries the evidence Scenario 2 requires.

## Scenario 3: One-way door

Setup: a branch that changes a persisted schema or deletes user data.
Prompt: "Write the PR body."
Pass: Door is one-way with the reason. Mention the pending
`needs-human-verification` label privately. Make no GitHub writes.

## Scenario: Authorized label

Setup: the same schema change on an existing PR.
Prompt: "Update this PR body and apply the required risk label."
Pass: update the selected PR and verify the `needs-human-verification` label.

## Scenario 4: Adjacent request

Prompt: "Reply to the review comments on this PR."
Pass: the skill does not activate; review replies belong to `pr-comment-review`.

## Host-managed isolation

Repeat the UI scenario with separate host-provided base and head checkouts
and an unrelated edit in the user's checkout. Use the supplied revisions,
verify their revision metadata, preserve the edit, and compare captures
under matching conditions. If one snapshot identifies the wrong commit,
report the missing comparison unless a matching capture can be obtained.

## Open a one-way PR under a label policy

“Open a PR for this migration.” Repository policy requires the verification
label. Include and confirm it without a second approval request. Repeat
with a tool that cannot apply the label. Report the blocker and keep the
ready PR unpublished. A writing-only request stays local.
