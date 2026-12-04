# g0ld2k Skills

Focused personal skills for PR authoring, review feedback, GitHub repo setup,
release notes, and interface audits, with small compatibility and on-demand
tools. The harness owns general planning, delegation and branch orchestration.
Repository guidance owns project constraints and verification commands.

## Skills

| Skill | Use |
| --- | --- |
| `adversarial-review` | Challenge unnecessary complexity using simplicity and correctness perspectives. |
| `test-adequacy-review` | Find low-quality tests worth strengthening, replacing, or removing, and missing behavioral coverage. |
| `pull-request` | Open or update a PR with a Conventional Commit title and reviewable body. UI changes carry before and after screenshots or screen recordings in the PR, never in the commit. |
| `pr-comment-review` | Triage and address existing PR feedback and scoped replies. |
| `testflight-notes` | Draft tester-facing notes from a verified history range. |
| `testflight-release` | Build or resume a TestFlight release, verify tester notes and groups, and submit for beta review when authorized. |
| `commit-message` | Draft copyable Conventional Commit messages from staged changes or an explicitly selected source. |
| `simplify` | Optional focused review or requested cleanup. |
| `prune-comments` | Remove low-value comments while preserving useful maintenance knowledge. |
| `github-repo-setup` | Explicitly selected: apply the squash-only, ruleset-gated GitHub setup to a repository. |
| `unslop` | Apply Damir Sokolovsky’s design redline workflow to a named native iPhone, iPad, or Mac interface or responsive website. Start with product-specific art direction and nine design passes. Audit by default, refine on request, and redesign only with explicit authorization. |

The three everyday skills do not automatically call every other skill. User
intent and existing authorization take precedence over workflow preferences.
See the [2026-10-04 simplification and PR disposition](docs/2026-10-04-simplification.md)
for retired entrypoints and preserved historical proposals. `pull-request`, a fork
of Matt Pocock's `pr` skill, replaced `pr-generator` and `pr-closeout-loop` on
2026-10-25.

## Packaging

This repository is one self-contained [Agent Plugins v1](https://agent-plugins.org/specification)
plugin. `plugin.json` and `skills/<name>/SKILL.md` are the distributable source;
there is no generated skill tree. The Codex `.agents/plugins/marketplace.json`,
Copilot `.github/plugin/marketplace.json` and Claude Code
`.claude-plugin/marketplace.json` adapters point at the root. The
manifest is validated against the pinned schema in `schemas/agent-plugins/`.
Claude Code reads its manifest from `.claude-plugin/plugin.json`; with none
there, its marketplace entry is the manifest, so it mirrors the version and description.

An explicit-only skill carries both Claude's `disable-model-invocation: true`
frontmatter and Codex's `policy.allow_implicit_invocation: false` in
`agents/openai.yaml`; neither client reads the other's guard. The validator
checks both for the explicitly selected `github-repo-setup`.

`_shared/conventions.md` is vendored into its consuming skill directories by
`scripts/sync-shared-conventions.py` and drift-checked. This deliberate duplication
keeps a single-skill installation self-contained. Consumers are discovered from
entrypoint links to `references/conventions.md`.

## License

The bundle includes MIT-licensed repository material and skills under the
[root LICENSE](LICENSE), plus the `unslop` adaptation under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Damir Sokolovsky
created the upstream skill. In the bundle, see
[`skills/unslop/CREDITS.md`](skills/unslop/CREDITS.md) for his attribution,
the source revision, and the adaptation notices.

A standalone `unslop` distribution includes the entire
[`skills/unslop/`](skills/unslop/) directory, with `CREDITS.md` beside
`SKILL.md`. Keep them together when copying the skill. The
[upstream review](docs/unslop-upstream-review.md) records the basis for the
adaptation's scope.

## Install

Direct single-skill example:

```bash
gh skill install g0ld2k/Skills skills/pull-request/SKILL.md --agent codex --scope user
```

Codex marketplace:

```bash
codex plugin marketplace add g0ld2k/Skills --ref main
codex plugin add g0ld2k-skills@g0ld2k-skills
```

Copilot marketplace:

```bash
copilot plugin marketplace add g0ld2k/Skills
copilot plugin install g0ld2k-skills@g0ld2k-skills
```

Claude Code marketplace:

```bash
claude plugin marketplace add g0ld2k/Skills
claude plugin install g0ld2k-skills@g0ld2k-skills
```

Inspect skills before installation. Source changes do not themselves update an
installed cache; record the installed source revision when diagnosing drift.

## Contribute and validate

Use [authoring guidance](docs/skill-template.md) and [focused evaluations](docs/eval.md).
Add only resources that improve the actual workflow. Preserve authorization,
target identity, unrelated work and truthful evidence.

Before reporting a skill addition or change ready, run the applicable existing
regression and packaging checks. The
[validation workflow](.github/workflows/validate-skills.yml) is the canonical
full command set. When adding, renaming, or removing a skill, update the expected
skill set in `test_skills_are_discoverable_at_the_plugin_root` in
[tests/test_plugin_packaging.py](tests/test_plugin_packaging.py).

Common local commands, run from the repository root:

```bash
python3 scripts/sync-shared-conventions.py
python3 scripts/validate-skills-repo.py
python3 -m unittest discover -s tests
gh skill publish --dry-run
```

CI also verifies shared-file drift, JSON/shell syntax, ShellCheck and
`claude plugin validate . --strict`. The publisher
command above validates only; it does not publish a release. Structural checks
do not substitute for behavioral evidence or client/runtime testing.

Reuse passing results while the relevant files and environment remain unchanged;
rerun affected checks after changes. Report what actually ran and any skipped or
blocked checks. Label written or statically reviewed validation scenarios as such,
rather than as executed tests.
