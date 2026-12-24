"""Guard against a second, divergent implementation of the same domain.

The compatibility modules at the package top level must stay pure re-exports
of the canonical ``core``/``metrics``/``figures`` packages.
"""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

from template_template import __all__ as PUBLIC_EXPORTS

SHIMS = {
    "template_template.introspection": "template_template.core.introspection",
    "template_template.contracts": "template_template.core.contracts",
    "template_template.inject_metrics": "template_template.metrics.inject_metrics",
    "template_template.architecture_viz": "template_template.figures.architecture_viz",
    "template_template.viz_palette": "template_template.figures.viz_palette",
    "template_template.figure_architecture_overview": "template_template.figures.figure_architecture_overview",
    "template_template.figure_comparative_matrix": "template_template.figures.figure_comparative_matrix",
    "template_template.figure_module_inventory": "template_template.figures.figure_module_inventory",
    "template_template.figure_pipeline_stages": "template_template.figures.figure_pipeline_stages",
    "template_template.paths": "template_template.core.paths",
}


@pytest.mark.parametrize(("shim_name", "canonical_name"), sorted(SHIMS.items()))
def test_compatibility_module_only_reexports_canonical_objects(shim_name: str, canonical_name: str) -> None:
    shim = importlib.import_module(shim_name)
    canonical = importlib.import_module(canonical_name)
    for name in shim.__all__:
        assert getattr(shim, name) is getattr(canonical, name), f"{shim_name}.{name} is not {canonical_name}.{name}"


@pytest.mark.parametrize("shim_name", sorted(SHIMS))
def test_compatibility_module_defines_no_logic(shim_name: str) -> None:
    module = importlib.import_module(shim_name)
    tree = ast.parse(Path(module.__file__).read_text(encoding="utf-8"))
    definitions = [
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    ]
    assert definitions == [], f"{shim_name} defines its own implementation instead of re-exporting"


def test_metrics_package_is_not_shadowed() -> None:
    """A stray ``src/template_template/metrics.py`` must not reappear."""
    metrics = importlib.import_module("template_template.metrics")
    assert hasattr(metrics, "__path__"), "template_template.metrics resolved to a module, not the package"


def test_public_exports_resolve() -> None:
    import template_template

    missing = [name for name in PUBLIC_EXPORTS if not hasattr(template_template, name)]
    assert not missing, f"public exports unavailable: {missing}"
