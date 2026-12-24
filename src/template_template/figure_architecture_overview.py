"""Compatibility shim for the former top-level architecture overview figure."""

from __future__ import annotations

from .figures.figure_architecture_overview import (
    generate_architecture_overview,
    generate_architecture_presentation_panels,
)

__all__ = [
    "generate_architecture_overview",
    "generate_architecture_presentation_panels",
]
