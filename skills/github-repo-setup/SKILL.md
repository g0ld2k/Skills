---
name: github-repo-setup
description: Use when asked to apply the squash-only, ruleset-gated GitHub setup for agent-written PRs to a repository.
license: MIT
disable-model-invocation: true
---

# GitHub repo setup

Configure squash merges, SHA-pinned GitHub-owned Actions, and a default-branch ruleset requiring CI, `Label gate` and `PR title`. Use the [setup script](scripts/apply-github-setup.sh) for settings, ruleset and verification.

## Preflight

1. Confirm the repository, default branch, existing protections, review policy and requested phases. For ruleset changes or verification, read recent PR head check runs with `gh api repos/OWNER/NAME/commits/<head-sha>/check-runs --paginate --jq '.check_runs[] | [.name, .app.id] | @tsv'` or an equivalent tool. Match the intended PR gate to its exact name and app ID from the same run. For Xcode Cloud, prefer the verified fast PR gate when repository policy leaves the choice open. If several gates still fit, resolve the choice before applying changes. If no supported gate exists, report the missing evidence and finish the audit.
2. Audit every `uses:` in default-branch workflows against the new policy. Identify replacements for actions outside `actions/*` or `github/*` and pin actions to full 40-character commit SHAs. If enforcement would break an existing check, wait for the maintainer to merge the workflow fixes before applying settings.
3. Preview each script write phase with `--dry-run` and show the proposed changes. Compare existing and proposed protections. General setup authorization excludes removing existing protections. Reuse authorization covering the target and changes. Ask about uncovered changes before applying them. For preview-only requests, stop after reporting the plan and available dry runs.

## Apply and verify

- **Settings.** Run `scripts/apply-github-setup.sh settings --repo OWNER/NAME` after preview and any prerequisite fixes. This sets merge options, disables Wiki and Projects, restricts Actions, sets the workflow token read-only and installs the verification label.
- **Workflows PR.** Prepare [Label gate](assets/workflows/pr-label-gate.yml) and [PR title](assets/workflows/pr-title.yml) under `.github/workflows/` with the workflow fixes. Add [Dependabot](assets/dependabot.yml) or merge its missing GitHub Actions entry into the existing file. Adapt the [AGENTS.md section](assets/agents-github-workflow.md) to the verified default branch, CI check and project-specific one-way changes. Update overlapping rules in place so reruns leave a single coherent section. Preserve unrelated instructions and document any stricter existing requirements. Include Codex review or reaction requirements only when the repository policy calls for them. Report any missing integration separately.
- **Merge boundary.** Use the `pull-request` skill to draft or open the PR within scope. Leave merging and auto-merge to the maintainer. Both checks use `pull_request_target` and need the default branch's workflow files. If either is missing there, report the pending merge and resume from the verified branch state later.
- **Ruleset.** After the workflows land, preview `scripts/apply-github-setup.sh ruleset --repo OWNER/NAME --ci-check '<name>' --ci-app-id <id> --dry-run`. Apply the authorized change without the preview flag. The script keeps existing approval settings, strictness and additional checks. It stops on conflicting check providers or multiple matching rulesets. Resolve those conflicts with the maintainer before proceeding.
- **Verification.** Run `scripts/apply-github-setup.sh verify --repo OWNER/NAME --ci-check '<name>' --ci-app-id <id>` with the same identity. Full setup requires exit zero and all checks reporting `ok`. For partial requests, verify the requested settings and identify any outstanding steps.
