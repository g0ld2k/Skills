## GitHub workflow
- Write and open PRs with the `pull-request` skill (g0ld2k/Skills). PRs are squash-merged: the PR title becomes the commit subject on `<default branch>` and the PR body becomes its message.
- Titles are Conventional Commit subjects (`fix(history): hide row separators`); the required "PR title" check enforces the format.
- The `<default branch>` ruleset allows squash merges only, requires linear history, and requires the "<CI check>", "Label gate" and "PR title" checks. Follow the repository’s additional review, check and branch freshness requirements.
- One-way doors: <this repo's list, e.g. persisted schema changes, data migrations, purchases>. Mark them one-way in Merge Danger and add the `needs-human-verification` label; the required "Label gate" check blocks merging until the maintainer removes it.
- Agents never enable auto-merge. The maintainer reviews every PR and is the only one who enables auto-merge.
