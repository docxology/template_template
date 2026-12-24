"""Compatibility shim for the former top-level injection module.

The implementation lives in :mod:`template_template.metrics.inject_metrics`.
"""

from __future__ import annotations

from .metrics.inject_metrics import (
    load_metrics,
    render_all_chapters,
    render_chapter,
    validate_all_resolved,
)

__all__ = [
    "load_metrics",
    "render_all_chapters",
    "render_chapter",
    "validate_all_resolved",
]
