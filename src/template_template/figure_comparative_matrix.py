"""Compatibility shim for the former top-level comparative matrix figure."""

from __future__ import annotations

from .figures.figure_comparative_matrix import (
    comparative_feature_matrix_data,
    generate_comparative_feature_matrix,
)

__all__ = [
    "comparative_feature_matrix_data",
    "generate_comparative_feature_matrix",
]
