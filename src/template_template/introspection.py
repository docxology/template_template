"""Compatibility shim for the former top-level introspection module.

The implementation lives in :mod:`template_template.core.introspection`.
"""

from __future__ import annotations

from .core.introspection import (
    CoverageConfig,
    InfrastructureReport,
    ModuleInfo,
    PipelineStage,
    ProjectAnalysis,
    _candidate_workspaces,
    _is_excluded_path,
    _load_opt_in_tags,
    _project_analysis_from_workspace,
    analyze_test_coverage_config,
    build_infrastructure_report,
    discover_infrastructure_modules,
    discover_projects,
    enumerate_numbered_scripts,
    load_pipeline_stages_from_yaml,
    resolve_template_repo_root,
)

__all__ = [
    "CoverageConfig",
    "InfrastructureReport",
    "ModuleInfo",
    "PipelineStage",
    "ProjectAnalysis",
    "analyze_test_coverage_config",
    "build_infrastructure_report",
    "discover_infrastructure_modules",
    "discover_projects",
    "enumerate_numbered_scripts",
    "load_pipeline_stages_from_yaml",
    "resolve_template_repo_root",
]
