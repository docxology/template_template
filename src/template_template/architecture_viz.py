"""Compatibility shim for the former top-level figure orchestrator.

The implementation lives in :mod:`template_template.figures.architecture_viz`.
"""

from __future__ import annotations

from .figures.architecture_viz import (
    comparative_feature_matrix_data,
    generate_all_architecture_figures,
    generate_architecture_overview,
    generate_comparative_feature_matrix,
    generate_module_inventory,
    generate_pipeline_stages,
)

__all__ = [
    "comparative_feature_matrix_data",
    "generate_all_architecture_figures",
    "generate_architecture_overview",
    "generate_comparative_feature_matrix",
    "generate_module_inventory",
    "generate_pipeline_stages",
]
