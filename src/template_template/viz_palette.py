"""Compatibility shim for the former top-level palette helpers.

The implementation lives in :mod:`template_template.figures.viz_palette`.
"""

from __future__ import annotations

from .figures.viz_palette import (
    ARCH_VIZ_COLORS,
    FIGURE_DPI,
    FONT_FLOOR,
    doc_badge,
    short_stage_label,
    stage_color,
)

__all__ = [
    "ARCH_VIZ_COLORS",
    "FIGURE_DPI",
    "FONT_FLOOR",
    "doc_badge",
    "short_stage_label",
    "stage_color",
]
