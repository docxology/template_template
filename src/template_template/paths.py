"""Compatibility shim for the former top-level paths module.

The implementation lives in :mod:`template_template.core.paths`.
"""

from __future__ import annotations

from .core.paths import (
    data_repo_root,
    locate_repo_root,
    manuscript_source_dir,
    verify_reference_inputs,
)

__all__ = [
    "data_repo_root",
    "locate_repo_root",
    "manuscript_source_dir",
    "verify_reference_inputs",
]
