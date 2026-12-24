"""Repository root discovery for template_template scripts."""

from __future__ import annotations

from pathlib import Path

from infrastructure.project.public_reference_session import ReferenceSession

_REFERENCE = ReferenceSession()


def locate_repo_root(from_path: Path) -> Path:
    """Return the template repository root containing ``infrastructure/``."""
    resolved = from_path.resolve()
    for candidate in (resolved, *resolved.parents):
        if (candidate / "infrastructure").is_dir() and (candidate / "pyproject.toml").is_file():
            return candidate
    sibling = resolved.parents[2] / "template"
    if (sibling / "infrastructure").is_dir():
        return sibling.resolve()
    raise FileNotFoundError(f"Could not locate template repo root from {from_path}")


def manuscript_source_dir(project_root: Path) -> Path:
    """Return the manuscript source directory for *project_root*.

    The consolidated layout stores source chapters under ``docs/manuscript/``;
    older exemplars and forked projects may still use a populated top-level
    ``manuscript/`` directory. Both layouts are supported, and a config-only
    legacy directory cannot shadow a populated consolidated tree.
    """
    conventional = project_root / "manuscript"
    documentation = project_root / "docs" / "manuscript"
    if documentation.is_dir() and (
        not conventional.is_dir() or not _has_numbered_chapters(conventional)
    ):
        return documentation
    return conventional


def _has_numbered_chapters(directory: Path) -> bool:
    """Return whether *directory* holds at least one numbered Markdown chapter."""
    try:
        return any(
            entry.is_file() and entry.suffix == ".md" and entry.name[:1].isdigit()
            for entry in directory.iterdir()
        )
    except OSError:
        return False


def data_repo_root(from_path: Path, *, explicit_root: Path | None = None) -> Path:
    """Select a complete bound DATA reference or retain ordinary source discovery."""
    reference = _REFERENCE.current(explicit_root=explicit_root)
    if reference is not None:
        return reference.root
    return locate_repo_root(explicit_root if explicit_root is not None else from_path)


def verify_reference_inputs() -> None:
    """Recheck a bound reference before accepting producer/test results."""
    _REFERENCE.verify()


__all__ = ["locate_repo_root", "manuscript_source_dir", "data_repo_root", "verify_reference_inputs"]
