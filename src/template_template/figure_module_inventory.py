"""Compatibility shim for the former top-level module inventory figure."""

from __future__ import annotations

from .figures.figure_module_inventory import (
    generate_module_inventory,
    generate_module_inventory_presentation_panels,
)

__all__ = [
    "generate_module_inventory",
    "generate_module_inventory_presentation_panels",
]
