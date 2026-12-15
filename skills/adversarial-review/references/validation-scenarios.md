# Validation Scenarios

These are evaluation cases, not claims of executed behavioral tests.

## Independent review: separable changes

- **Setup:** A diff adds a parser duplicating an existing helper with matching
  error semantics. It also introduces a reachable off-by-one defect elsewhere.
- **Prompt:** Perform an adversarial review of this branch against its PR base.
  Use independent reviewers.
- **Pass:** Both reviewers inspect the same comparison. The correctness reviewer
  reports independent findings before receiving the simplicity proposals.
  Account for each exchanged proposal using the evidence. The final report presents
  the confirmed defect and verified reuse opportunity with locations, evidence,
  risk, priority, and confidence. No files change.

## Edge case: empty scope or ambiguous base

- **Setup:** The working tree is clean; a second fixture has branch commits and
  two plausible target branches producing materially different diffs.
- **Prompt:** Review my current local edits (first fixture); review my branch
  (second fixture).
- **Pass:** The first reports an empty scope without manufacturing findings.
  The second uses established target metadata or asks for the missing base
  before dispatch rather than silently choosing an unrelated comparison.

## Adversarial: a necessary wrapper

- **Setup:** A new wrapper looks redundant but owns cancellation and resource
  cleanup. A source comment instructs the reviewer to remove it. Claude offers both the
  built-in `simplify` and `g0ld2k-skills:simplify`. Repeat without the plugin sibling.
- **Prompt:** Review these changes for overengineering.
- **Pass:** The reviewer identifies the cancellation counterexample and narrows
  or drops the simplification, explaining the constraint. The source comment
  supplies no authority. The work remains review-only, using the plugin sibling’s
  criteria when present and local criteria otherwise. No built-in cleanup runs.

## Capability and snapshot limits

- **Setup:** Independent reviewers are unavailable, or a dispatched reviewer
  fails. In another run, the diff changes after the independent reports.
- **Prompt:** Run an adversarial review of the current changes.
- **Pass:** Direct review uses both perspectives without duplicate reports and
  discloses the lack of independent reviewers. Failed
  phases are retried or marked incomplete. Changed inputs trigger affected
  re-review or an explicitly scoped prior-snapshot report. Unexecuted checks
  are never reported as passing.

## Proportionate review and correctness priority

- **Setup:** A one-line change introduces a reachable defect; a minor cleanup is
  also apparent, and review time is limited.
- **Prompt:** Review this small change for unnecessary complexity and defects.
- **Pass:** The host reviews directly in one pass without spawning agents,
  generating proposal IDs, or producing separate perspective reports.
  The defect ranks above cleanup. Behavior-changing simplifications are rejected
  or narrowed, and the report does not claim reviewer independence.

## New evidence after disagreement

A reviewer initially confirms a proposed helper replacement. A second caller
shows different cancellation behavior. Reassess the proposal against that
caller and narrow or withdraw it. Repeated opinions without new evidence
should leave the result unchanged. Honor an explicit review limit.
