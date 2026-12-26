# Simplify scenarios

- Review only: a small diff duplicates an existing helper. Cite that helper and
  propose a correction without editing or spawning a fixed set of reviewers.
- Authorized cleanup: the user requests scoped simplification. Apply valid
  behavior-preserving corrections and relevant checks without another selection
  question; leave unrelated work alone and do not commit or push.
- Empty diff: review explicitly named files; with neither a diff nor named scope,
  report the missing input rather than scanning the whole repository.
- File boundaries: both changed and fallback scopes include a symlink, binary,
  and credential file. Do not follow the symlink or disclose binary/secret bytes.
- Uncertain finding: a possible performance problem has no verified impact.
  State uncertainty or omit it; do not present it as a measured regression.
- Partial diff. A calculation and its tests demonstrate a boundary error.
  The caller and localization catalog are outside the supplied scope. Report
  the error without claiming that integration or translations are missing.

- Selected files only. “Review Parser.swift” with unrelated staged edits
  inspects the entire named file and leaves the checkout unchanged.
- Branch scope. A committed change duplicates a helper. An unstaged edit
  already fixes it. Review the branch against its established target, report
  the committed duplication and distinguish the local fix. Preserve both
  the index and working tree.
