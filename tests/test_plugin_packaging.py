#!/usr/bin/env python3
"""Regression tests for the Agent Plugins v1 repository shape."""

from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import ModuleType
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "plugin.json"
SCHEMA = ROOT / "schemas" / "agent-plugins" / "1.0.0" / "plugin.schema.json"
SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
UNSLOP = ROOT / "skills" / "unslop"


def load_script(name: str) -> ModuleType:
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(ROOT / "scripts"))
    return module


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class PluginManifestTests(unittest.TestCase):
    def test_manifest_declares_the_pinned_schema(self) -> None:
        manifest = read_json(MANIFEST)

        self.assertEqual(manifest["$schema"], SCHEMA_URL)
        self.assertEqual(manifest["name"], "g0ld2k-skills")

    def test_manifest_uses_only_schema_defined_fields(self) -> None:
        manifest = read_json(MANIFEST)
        allowed = set(read_json(SCHEMA)["properties"])

        self.assertEqual(set(manifest) - allowed, set())

    def test_validator_accepts_the_manifest(self) -> None:
        validator = load_script("validate-skills-repo")
        errors: list[str] = []

        validator.validate_plugin_manifest(errors)

        self.assertEqual(errors, [])

    def test_validator_rejects_a_field_the_schema_forbids(self) -> None:
        errors = self._errors_for({"category": "Developer Tools"})

        self.assertTrue(any("category" in error for error in errors), errors)

    def test_validator_enforces_types_items_and_nested_objects(self) -> None:
        """The pinned schema constrains more than the top-level field set."""
        for mutation, expected in (
            ({"version": []}, "version"),
            ({"keywords": "not-an-array"}, "keywords"),
            ({"keywords": ["ok", 5]}, "keywords[1]"),
            ({"author": {"bogus": 1}}, "author"),
            ({"extensions": "str"}, "extensions"),
            ({"name": "a--b"}, "name"),
            ({"name": "a" * 65}, "name"),
        ):
            with self.subTest(mutation=mutation):
                errors = self._errors_for(mutation)
                self.assertTrue(
                    any(expected in error for error in errors),
                    f"{mutation} produced {errors}",
                )

    def _errors_for(self, mutation: dict) -> list[str]:
        validator = load_script("validate-skills-repo")
        errors: list[str] = []
        original = MANIFEST.read_text(encoding="utf-8")
        manifest = read_json(MANIFEST)
        manifest.update(mutation)
        MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        try:
            validator.validate_plugin_manifest(errors)
        finally:
            MANIFEST.write_text(original, encoding="utf-8")
        return errors


class RepositoryShapeTests(unittest.TestCase):
    def test_skills_are_discoverable_at_the_plugin_root(self) -> None:
        skill_dirs = [
            path for path in (ROOT / "skills").iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        ]

        self.assertEqual(
            {path.name for path in skill_dirs},
            {"adversarial-review", "commit-message", "github-repo-setup", "pr-comment-review",
             "prune-comments", "pull-request", "simplify", "test-adequacy-review",
             "testflight-notes", "testflight-release", "unslop"},
        )

    def test_generated_packaging_layer_is_absent(self) -> None:
        for stale in ("plugins", "packaging"):
            self.assertFalse((ROOT / stale).exists(), f"{stale}/ must not exist")
        self.assertFalse((ROOT / "scripts" / "generate-plugin-packages.py").exists())

    def test_root_plugin_json_is_the_only_manifest(self) -> None:
        """Claude Code treats the marketplace entry as the manifest when none exists."""
        for duplicate in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            self.assertFalse((ROOT / duplicate).exists(), f"{duplicate} must not exist")
        self.assertEqual(
            sorted(path.name for path in (ROOT / ".claude-plugin").iterdir()),
            ["marketplace.json"],
        )

    def test_marketplace_adapters_point_at_the_repository_root(self) -> None:
        codex = read_json(ROOT / ".agents" / "plugins" / "marketplace.json")
        copilot = read_json(ROOT / ".github" / "plugin" / "marketplace.json")
        claude = read_json(ROOT / ".claude-plugin" / "marketplace.json")

        self.assertEqual([p["name"] for p in codex["plugins"]], ["g0ld2k-skills"])
        self.assertEqual(codex["plugins"][0]["source"]["path"], ".")
        self.assertEqual([p["name"] for p in copilot["plugins"]], ["g0ld2k-skills"])
        self.assertEqual(copilot["plugins"][0]["source"], ".")
        # The install id is <entry name>@<marketplace name>.
        self.assertEqual(claude["name"], "g0ld2k-skills")
        self.assertEqual([p["name"] for p in claude["plugins"]], ["g0ld2k-skills"])
        self.assertEqual(claude["plugins"][0]["source"], "./")

    def test_validator_catches_adapter_drift_from_the_root_manifest(self) -> None:
        """The generated packaging layer used to guarantee this by construction."""
        validator = load_script("validate-skills-repo")
        mutations = (
            ({"version": "9.9.9"}, "version must match"),
            ({"description": "drifted"}, "description must match"),
            ({"source": "./plugins/g0ld2k-skills"}, "source must point at"),
            # Deleting a mirrored field must fail too: treating absence as
            # "synchronized" let a deletion through while catching a replacement.
            ({"version": None}, "must declare version"),
            ({"description": None}, "must declare description"),
        )
        for adapter in (
            ROOT / ".github" / "plugin" / "marketplace.json",
            ROOT / ".claude-plugin" / "marketplace.json",
        ):
            original = adapter.read_text(encoding="utf-8")
            for mutation, expected in mutations:
                with self.subTest(adapter=adapter.parent.name, mutation=mutation):
                    data = json.loads(original)
                    for key, value in mutation.items():
                        if value is None:
                            data["plugins"][0].pop(key, None)
                        else:
                            data["plugins"][0][key] = value
                    adapter.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
                    errors: list[str] = []
                    try:
                        validator.validate_plugin_manifest(errors)
                    finally:
                        adapter.write_text(original, encoding="utf-8")
                    self.assertTrue(
                        any(expected in error for error in errors),
                        f"{mutation} produced {errors}",
                    )


class UnslopPackagingTests(unittest.TestCase):
    def test_standalone_directory_contains_only_guidance_metadata_and_credits(self) -> None:
        for path in UNSLOP.rglob("*"):
            name = path.relative_to(UNSLOP).as_posix()
            with self.subTest(path=name):
                self.assertFalse(path.is_symlink())
                if path.is_dir():
                    continue
                self.assertTrue(path.is_file())
                self.assertTrue(path.suffix == ".md" or name == "agents/openai.yaml")
                self.assertFalse(path.stat().st_mode & 0o111)

    def test_attribution_is_discoverable_in_both_distributions(self) -> None:
        skill = (UNSLOP / "SKILL.md").read_text(encoding="utf-8")
        credits = (UNSLOP / "CREDITS.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertRegex(skill, r"\]\((?:\./)?CREDITS\.md\)")
        self.assertIn("(skills/unslop/CREDITS.md)", readme)
        self.assertIn("Damir Sokolovsky", credits)
        self.assertIn("620163eedb3529d9cd23a3994ed8d287d06f760d", credits)
        self.assertIn("https://creativecommons.org/licenses/by/4.0/", credits)
        self.assertNotIn("license", read_json(MANIFEST))

    def test_validator_requires_cc_by_only_for_unslop(self) -> None:
        validator = load_script("validate-skills-repo")
        errors: list[str] = []
        validator.validate_skills(errors)
        self.assertEqual(errors, [])
        parse_frontmatter = validator.parse_frontmatter

        def swap_licenses(path: Path) -> tuple[dict[str, object], str | None]:
            data, error = parse_frontmatter(path)
            if path.parent.name == "unslop":
                data["license"] = "MIT"
            elif path.parent.name == "commit-message":
                data["license"] = "CC-BY-4.0"
            return data, error

        with patch.object(validator, "parse_frontmatter", swap_licenses):
            validator.validate_skills(errors)

        self.assertCountEqual(errors, [
            "skills/commit-message/SKILL.md: license must be MIT",
            "skills/unslop/SKILL.md: license must be CC-BY-4.0",
        ])


class ExplicitOnlyInvocationTests(unittest.TestCase):
    """Both install paths need their own guard; neither client reads the other's."""

    EXPLICIT_ONLY = ("github-repo-setup",)

    def test_claude_guard_present_in_frontmatter(self) -> None:
        for name in self.EXPLICIT_ONLY:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("disable-model-invocation: true", text)

    def test_codex_guard_present_in_openai_yaml(self) -> None:
        for name in self.EXPLICIT_ONLY:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "agents" / "openai.yaml").read_text(encoding="utf-8")
                self.assertIn("allow_implicit_invocation: false", text)

    def test_validator_requires_the_claude_guard(self) -> None:
        validator = load_script("validate-skills-repo")
        skill = ROOT / "skills" / self.EXPLICIT_ONLY[0] / "SKILL.md"
        original = skill.read_text(encoding="utf-8")
        skill.write_text(original.replace("disable-model-invocation: true\n", ""), encoding="utf-8")
        errors: list[str] = []
        try:
            validator.validate_skills(errors)
        finally:
            skill.write_text(original, encoding="utf-8")

        self.assertTrue(any("disable-model-invocation" in e for e in errors), errors)


class SharedConventionsTests(unittest.TestCase):
    def test_consumers_come_from_skill_instructions(self) -> None:
        shared = load_script("shared_conventions")

        consumers = shared.consumer_names(ROOT / "skills")

        self.assertIn("pr-comment-review", consumers)
        self.assertNotIn("commit-message", consumers)
        self.assertNotIn("testflight-notes", consumers)
        for name in consumers:
            skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("references/conventions.md", skill)


if __name__ == "__main__":
    unittest.main()
