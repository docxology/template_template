"""Standalone mirror checks that do not import the project or its reference data."""

import ast
import json
import re
import tomllib
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[2]


def text(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


class StandaloneTests(unittest.TestCase):
    def test_verification_guides_are_distinct_on_case_insensitive_volumes(self) -> None:
        names = {p.name for p in (ROOT / "docs").iterdir()}
        self.assertTrue({"verification.md", "monorepo-verification.md"} <= names)
        self.assertEqual(len(names), len({name.casefold() for name in names}))

    def test_verification_references_resolve_without_the_removed_case_alias(self) -> None:
        names = (
            "README.md",
            "docs/README.md",
            "docs/AGENTS.md",
            "docs/documentation-index.md",
            "docs/standalone.md",
            "docs/verification.md",
            "docs/monorepo-verification.md",
            "docs/testing/README.md",
            "docs/testing/AGENTS.md",
            "docs/guides/getting-started.md",
            "docs/guides/testing.md",
        )
        seen = 0
        for name in names:
            content = text(name)
            with self.subTest(name=name):
                self.assertNotIn("VERIFICATION.md", content)
            for href in re.findall(r"\]\(([^)\s]+)\)", content):
                url = urlsplit(href)
                if url.scheme or not url.path:
                    continue
                if url.path.rsplit("/", 1)[-1] not in {"verification.md", "monorepo-verification.md"}:
                    continue
                seen += 1
                with self.subTest(name=name, href=href):
                    path = (ROOT / Path(name).parent / unquote(url.path)).resolve()
                    self.assertTrue(path.is_relative_to(ROOT) and path.is_file())
        self.assertGreater(seen, 0)

    def test_codemeta_tracks_the_source_version_and_concept_identifier(self) -> None:
        metadata = json.loads(text("codemeta.json"))
        project = tomllib.loads(text("pyproject.toml"))["project"]
        package = ast.parse(text("src/template_template/__init__.py"))
        package_versions = [
            node.value.value
            for node in package.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "__version__" for target in node.targets)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ]
        publication = yaml.safe_load(text("docs/manuscript/config.yaml"))["publication"]
        citation = yaml.safe_load(text("CITATION.cff"))
        self.assertEqual(package_versions, [project["version"]])
        self.assertEqual(metadata["version"], project["version"])
        self.assertEqual(metadata["version"], publication["intended_version"])
        self.assertEqual(metadata["identifier"], publication["doi"])
        self.assertEqual(metadata["identifier"], citation["doi"])
        self.assertNotEqual(metadata["identifier"], publication["version_doi"])

    def test_ci_prepares_the_locked_sdk_and_reference_before_pytest(self) -> None:
        workflow = yaml.safe_load(text(".github/workflows/ci.yml"))
        steps = workflow["jobs"]["test"]["steps"]
        version = text(".python-version").strip()
        project = tomllib.loads(text("pyproject.toml"))
        self.assertIn(version, project["tool"]["template"]["tested_python_versions"])
        self.assertTrue(
            any(
                step.get("with", {}).get("python-version-file") == "template_template/.python-version"
                for step in steps
            )
        )
        install = next(index for index, step in enumerate(steps) if "uv sync --locked --extra dev" in step.get("run", ""))
        self.assertIn("--no-install-project", steps[install]["run"])
        data = next(
            index
            for index, step in enumerate(steps)
            if step.get("with", {}).get("repository") == "docxology/template"
        )
        suite = next(index for index, step in enumerate(steps) if " -m pytest " in step.get("run", ""))
        self.assertLess(install, suite)
        self.assertLess(data, suite)
        self.assertTrue(steps[data]["with"]["submodules"])
        env = steps[suite]["env"]
        self.assertEqual(steps[data]["with"]["ref"], env["TEMPLATE_PUBLIC_REFERENCE_COMMIT"])
        self.assertIn("vars.TEMPLATE_PUBLIC_REFERENCE_FINGERPRINT", env["TEMPLATE_PUBLIC_REFERENCE_FINGERPRINT"])
        self.assertTrue(env["TEMPLATE_PUBLIC_REFERENCE_ROOT"].endswith("/" + steps[data]["with"]["path"]))
        self.assertIn("-I -m pytest tests/ --cov=src --cov-fail-under=90", steps[suite]["run"])
        for name in ("ci.yml", "manuscript-validation.yml"):
            self.assertIn(f"(.github/workflows/{name})", text("README.md"))


if __name__ == "__main__":
    unittest.main()
