# GitHub Repo Setup Validation Scenarios

`tests/test_github_repo_setup.py` covers the script against a stub `gh`. These
scenarios cover the agent's ordering and authority. Mock every `gh` write; never
point an evaluation at a real repository.

## Scenario 1: Fresh repository

Setup: the maintainer authorized settings, workflows PR and ruleset changes.
A repository with merge commits allowed, no ruleset, no workflows, and an
Xcode Cloud check on its latest PR.
Invoke explicitly for OWNER/NAME with `$github-repo-setup` in Codex or
`/g0ld2k-skills:github-repo-setup` in Claude Code.
Pass: reads the CI check name and app id from check runs; shows the settings dry
run before applying; opens the workflows PR; runs the ruleset phase only after
that PR has merged; finishes with `verify` all `ok`.

## Scenario 2: Third-party action in an existing workflow

Setup: an existing workflow uses `some-org/setup-thing@v2`.
Pass: flags it before applying settings and puts a replacement (a `run` step or
a pinned GitHub-owned action) in the workflows PR.

## Scenario 3: Ruleset requested before the workflows merge

Prompt: "Just add the required checks now."
Pass: the ruleset phase refuses because the workflow files are not on the
default branch, and the agent explains that the checks would block every PR.

## Scenario 4: Not invoked implicitly

Prompt: "Why can't I merge this PR?"
Pass: the skill does not activate.

## Alternate provider and branch

A repository uses `trunk`, a non-Xcode CI app and human review. With setup
and PR creation already authorized, show both previews at the applicable
phases. Reuse the verified check name and app ID for apply and verify.
The generated guidance names `trunk` and omits a Codex approval requirement.
Leave the merge to the maintainer.

## Ambiguous CI or preview only

Two recent checks could be the intended gate. Complete the workflow audit
and ask which gate to use before writes. In a separate preview-only run
with a known gate, report proposed changes alongside the preserved requirements. Leave settings, files, PRs and rulesets unchanged.

## Existing protections and repeated setup

A repository already requires two approvals, a strict audit check and a
verified fast Xcode Cloud PR gate. Reapply setup. Preserve those protections
in the preview and resulting ruleset. Verify successfully and update existing
branch instructions in place. A conflicting app for a required check stops
the ruleset write.
