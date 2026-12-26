---
name: simplify
description: Review or simplify a specified code change for reuse, clarity, and avoidable work.
license: MIT
---

# Simplify

Honor the requested files or comparison even when other local edits exist.
For a named file without a requested diff, review the whole file as it
stands. For a branch or PR, compare its head with the merge-base of its
established target. For a commit, use its parent. Ask when competing bases or parents
materially change the result. Read the selected versions.

For an unspecified local scope, inspect staged and unstaged changes. If
empty, use files edited during this task or report the missing scope.
Before editing, verify the selected changes still match the checkout.
Preserve unrelated work and flag conflicts that prevent safe edits.

Inspect surrounding code when it helps verify a finding. Preserve file types:
show symlink targets without following them, describe binary changes without
printing bytes, and do not expose secret-bearing files or broad unrelated trees.
These boundaries apply to referenced-file fallback as well as changed files.

Look for existing utilities, redundant state, leaky abstractions, needless
indirection, repeated work, or unbounded resource use. Do not invent a new
abstraction merely to remove a small duplication. Separate demonstrated bugs
and material efficiency issues from optional style preferences.

Review a small diff directly. Delegate independent portions only when useful
and authorized; never require a fixed reviewer count. Combine overlapping
findings and cite concrete locations, impact, confidence and a proposed change.
Omit speculative findings or explain their uncertainty.
For a partial diff, do not report missing integration or supporting resources
as defects solely because they are outside the supplied scope.

Return findings unless the user requested cleanup or already authorized
implementation. Selecting files or a base sets scope only. Apply authorized
behavior-preserving fixes directly. Ask about consequential behavior changes
or unclear scope. Number independent choices when selection is useful.

Preserve unrelated changes and requested behavior. Validate affected behavior
and repository-required checks; reuse unaffected successful verification.
Report what changed, meaningful deferred findings, and actual validation. This
skill does not authorize commits, pushes, messages, or merges.

When changing review scope or selection behavior, use the relevant
[validation scenarios](references/validation-scenarios.md).
