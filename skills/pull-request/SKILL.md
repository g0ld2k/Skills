---
name: pull-request
description: Use before opening a pull request or writing or editing its title or body, with any tool (`gh pr create`, `gh pr edit`, an API or connector). Covers the screenshots and screen recordings a UI change requires.
license: MIT
metadata:
  forked-from:
    skill: pr
    author: Matt Pocock
    url: "https://github.com/mattpocock/skills"
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

Forked from Matt Pocock's `pr` skill; see [CREDITS.md](CREDITS.md).

For a writing request, return the proposed text and any pending actions locally. Publish or modify a PR only within the authorization for that target. A local draft and a draft PR on GitHub are separate outcomes.

The title is a Conventional Commit subject: `type(scope): subject`, lowercase, no trailing period. Squash merges make it the commit subject on the default branch.

Use this template for writing the PR body:

```markdown
<one or two plain sentences: what changed and why>

## Summary

<brief explanation, with a visual when it clarifies the change>

## Evidence

- **Before:** <screenshot/recording/output/failing test run>
  **After:** <screenshot/recording/output/passing test run>

<UI change: surfaces, appearances or accessibility settings not captured, and why>
<no UI change: No visible change>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
```

## Sections

Skip all preambles and keep prose brief. Use the user's domain language from `GLOSSARY.md` when the repo has one.

### Opening sentences

Squash merges use the PR body as the commit message, and `testflight-notes` drafts release notes from those messages, so the opening sentences say in plain words what changed for the user and why.

### Summary

Use brief prose when it makes the change clear. For logic, structure, or
control flow that is harder to follow in prose, choose the smallest visual
that explains it. See [summary examples](references/summary-examples.md) for
pseudocode, trees, diagrams, and diff sketches.

### Evidence

Concrete evidence that the change works. Show a before and after.

For a logic change, show the relevant test as pseudocode and cite the observed test result or console output. Include both runs when you have failing and passing evidence.

A UI change is anything a person sees or operates: a screen, page, component, copy, symbol, animation, interaction or terminal output. It carries visual evidence in the PR body:

- **Static change** (layout, color, copy, symbol): before and after screenshots of the same screen, on the same device, with the same appearance and data.
- **Flow, animation or interaction change**: a screen recording of the new behaviour, plus a before recording when it replaces existing behaviour.
- **Terminal output**: the same command's before and after output as text blocks serves as the screenshots.

Follow repository guidance and the requested isolation method. Match each capture source to the selected base or head using its commit SHA or the host’s revision metadata. Account for any local edits included in the proposed change. Capture both under equivalent conditions, preserving the user's checkout and unrelated work. If either revision cannot be captured, identify the missing comparison. Inspect the changed UI at the size people will see it and compare it with the supplied design reference when available. For an interactive change, perform the affected action and report what happened.

Under the media, name each surface, appearance or accessibility setting the change reaches that you did not capture (another device size, dark mode, a larger text size, a screen reader) and why. Give every image alt text that says what it shows, such as `Settings in dark mode with Save in the toolbar`. Video takes no alt text, so give each recording a one-line caption saying what it shows.

A PR with no UI change says "No visible change" under Evidence.

#### Attaching media

Keep media out of commits. Save captures beside the body file in a temporary directory outside the working tree. Share absolute local paths only in the private response to the user.

Before publishing, check which permitted tool can attach the captures. With `gh` 2.102 or later, reference each image as `![alt](./after.png)` and pass `--attach './after.png#alt text'` to `gh pr create` or `gh pr edit`. Paths resolve from the `--body-file` directory. If another tool opened the PR, attach to that same PR.

If upload fails, check the current PR and attachments before retrying. Try another permitted upload method for missing files. Read back the PR body and match each capture to its uploaded attachment URL, such as a `github.com/user-attachments` link. Use authenticated access when needed. A private link failing anonymously does not establish a missing upload.

If upload remains blocked, preserve the captures and finish the text locally. Tell the user which files remain and where to find them. Keep an existing PR's status unchanged. Open a draft PR with missing media only when the user has authorized that fallback. Otherwise ask before substituting a draft for a requested ready PR. In an authorized draft, describe each missing capture where it belongs and report the evidence as incomplete.

### Merge Danger

Describe whether it's a one-way or two-way door. You can walk back through two-way doors, but not one-way doors. A PR that is cheap to roll back is lower risk. Changes that involve destructive actions or hard-to-reverse decisions are one-way doors.

For a one-way door, flag the need for human verification. Where repository policy requires `needs-human-verification`, include it in authorized PR creation unless the user restricts labeling. Confirm the label on the PR. If the tool can only label after creation, use an authorized draft to apply and verify the label before marking it ready. If that path lacks authorization or support, keep the text local and report the blocker. For an existing PR, apply the label within the authorized scope. For text-only requests, report the pending label privately. The maintainer removes it after checking by hand.

The blast radius is the potential impact or scope of the changes introduced by this PR. Consider all possibilities. Examples are layout shift, breakages for consumers, mobile responsiveness, etc.
