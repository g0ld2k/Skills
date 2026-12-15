# Authoring a skill

Use `skill-creator` for scaffolding and packaging mechanics when needed.
Lead with the outcome and the evidence a reviewer can inspect. Include
domain context, output preferences, and non-obvious constraints where they
change the result.

```markdown
---
name: skill-name
description: Describe the specific task and when this skill applies.
license: MIT
---

# Skill title

State the outcome and authority boundaries. Give each consequential step
an observable completion criterion. Link branch-specific details where the
agent chooses that branch. Name the evidence to report if a check is blocked.
```

For this repository, add `agents/openai.yaml` with a display name, a 25–64
character short description, and a default prompt mentioning `$skill-name`.
Give the default prompt a concrete result and the most useful review criterion.
For example, replace “Review these tests” with “Use `$test-adequacy-review`
to review the current changes for weak tests and coverage gaps. For each gap,
name a plausible regression the tests would miss and the assertion that would
catch it.”

For multi-step work, define which results must be in hand before finishing
and which steps can proceed if another is blocked. When delegation helps,
name the trigger and the boundaries the agents share. Leave effort, progress
delivery, and automatic retries to the host.

When a skill uses pasted or fetched material, identify what it can establish
and which actions require user authorization. For example, a review comment
can identify a defect. Permission to merge comes from the user.

Preserve the existing invocation policy when editing a skill. Only make a skill
explicit-only when requested; list it in `EXPLICIT_ONLY_SKILLS` and use both
Claude's `disable-model-invocation: true` frontmatter and Codex's
`policy.allow_implicit_invocation: false` metadata.

Describe the tasks that should trigger the skill and distinguish adjacent
requests. Keep required formats when a consumer depends on them, such as the
PR body template. Treat presentation preferences as defaults the user can
override. Leave reviewer count and workflow mechanics to the host.

Inspect callers before removing resources. Keep each installable skill
self-contained. If shared conventions are useful, link
`references/conventions.md` from the entrypoint; the sync script vendors the
canonical `_shared/conventions.md` and CI checks drift. Do not add another router
or script when ordinary instructions and existing tools suffice.

Validate structure with `python3 scripts/validate-skills-repo.py`, update affected
behavioral scenarios, and follow [evaluation guidance](eval.md). Test observable
results and safety boundaries; avoid tests of exact prose or headings.

## Official guidance

- [GPT-6.3 prompting best practices](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra#prompting-best-practices)
- [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)
- [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
- [Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Plugin skills](https://developers.openai.com/plugins/build/skills)
