"""Compatibility shim for the former top-level contracts module.

The implementation lives in :mod:`template_template.core.contracts`.
"""

from __future__ import annotations

from .core.contracts import (
    MATRIX_SCHEMA_VERSION,
    METRICS_RECEIPT_SCHEMA_VERSION,
    METRICS_SCHEMA_VERSION,
    STEGANOGRAPHY_RECEIPT_SCHEMA_VERSION,
    build_metrics_receipt,
    build_steganography_defaults_receipt,
    validate_comparative_matrix_lockstep,
    validate_metrics_payload,
    validate_metrics_receipt,
    validate_steganography_defaults_receipt,
)

__all__ = [
    "MATRIX_SCHEMA_VERSION",
    "METRICS_RECEIPT_SCHEMA_VERSION",
    "METRICS_SCHEMA_VERSION",
    "STEGANOGRAPHY_RECEIPT_SCHEMA_VERSION",
    "build_metrics_receipt",
    "build_steganography_defaults_receipt",
    "validate_comparative_matrix_lockstep",
    "validate_metrics_payload",
    "validate_metrics_receipt",
    "validate_steganography_defaults_receipt",
]
