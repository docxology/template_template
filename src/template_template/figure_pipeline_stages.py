"""Compatibility shim for the former top-level pipeline stages figure."""

from __future__ import annotations

from .figures.figure_pipeline_stages import (
    generate_pipeline_presentation_panels,
    generate_pipeline_stages,
)

__all__ = [
    "generate_pipeline_presentation_panels",
    "generate_pipeline_stages",
]
