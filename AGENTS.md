# Maintaining Skills

- When writing or editing agent instructions, use `writing-for-agents` when available. For skill changes, follow [the authoring guide](docs/skill-template.md). Keep each skill installable on its own and preserve its invocation policy unless asked to change it.
- For behavior or trigger changes, follow [the evaluation guide](docs/eval.md) and update affected scenarios. Distinguish structural checks, model evaluations, and live client results.
- For shared conventions, edit [the source](_shared/conventions.md), then run `python3 scripts/sync-shared-conventions.py`. Include the synchronized copies.
- When adding, renaming, or removing a skill, check [packaging](README.md#packaging) and update the expected skill set in [the discovery test](tests/test_plugin_packaging.py).
- Before reporting a change ready, run applicable checks from [the validation workflow](.github/workflows/validate-skills.yml). Report what ran and any gaps.
