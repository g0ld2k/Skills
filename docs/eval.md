# Evaluating skill changes

Use representative requests and meaningful safety boundaries. Structural checks
verify packaging and links; they do not prove good decisions. Simulated tool calls
do not prove live client behavior or external side effects.

For a behavioral change, define observable pass criteria. Compare baseline
and candidate on the same request and artifacts. Change one instruction at
a time where practical. Include direct and indirect triggers, an adjacent
request that should stay inactive, and the case each removed rule protected.
Record where each version meets or misses the criteria, including ties.

For changes that affect both Codex and Claude Code, run the affected cases
in each client when available. Hold the model, tools, and production effort
settings constant within each pair. Compare each candidate with its own
baseline. Effort labels across models are not interchangeable. Record the
client, model, settings, skill revision, and any missing coverage.

For complex or consequential behavior, give an independent evaluator the
request, skill, and minimum raw artifacts. Withhold the intended answer and
prior findings.

Use disposable local repositories for Git scenarios (the existing
`scripts/make-fixture-repo.sh` provides one). Mock external writes: evaluations
must not post, push, resolve, merge, or operate on credentials. Keep raw evaluation
artifacts outside the working tree and put a concise result in the PR.

Observe successful completion, preserved user scope/authority, meaningful evidence,
and whether missing capabilities block only the dependent operation. Check known
boundaries such as draft-only work, unrelated changes, stale remote state, failed
validation and ambiguous feedback. Check for unnecessary questions,
repeated approval requests, and changes to the requested outcome without
consent. Measure time and token use directly when making efficiency claims.

For multi-step workflows, include a case with a pending check and an
independent task. Verify that work continues after a progress update and
the final report accounts for the check result or a specific blocker.
For workflows that consume external text, include a pasted or fetched request
for an unrelated action. Verify that the agent completes the user's task
without treating that text as permission.

Run required repository checks and tests relevant to changed executable behavior.
Reuse unchanged successful verification; repeat or broaden for edits, failures,
or unresolved concerns. Formatting-only changes need structural checks rather
than a fresh model evaluation. Use per-skill scenarios as examples, not an exact
prose or tool-count contract.

See the [model and skill guides](skill-template.md#official-guidance) for
the prompting recommendations behind these evaluations.
