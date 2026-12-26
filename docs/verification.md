# Verification

This page is the repository-standard verification entry point for
`template_template`. The project-specific verification routine — including the
full gate checklist, monorepo-qualified commands, and expected oracles — lives
in [VERIFICATION.md](VERIFICATION.md).

## Standalone checks

Run commands from the repository root with the declared Python environment
(`requires-python >= 3.14` and the dependencies in `pyproject.toml`):

```bash
python -m pytest -q
```

The same test command is available through [`../run.sh`](../run.sh). CI runs
the suite in `.github/workflows/ci.yml` on pull requests and pushes.

Tests under `tests/` cover the template metadata, figures, metrics, helpers,
and publication-consistency checks. Full architecture-figure regeneration,
manuscript-metric injection, and pinned SDK verification commands are
documented in [VERIFICATION.md](VERIFICATION.md).

## What each surface proves

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` (or `./run.sh`) |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | version `2.0.0` agrees across `pyproject.toml`, `CITATION.cff`, package metadata, and `CHANGELOG.md` |

Tests should pass from a clean, prepared environment; record exact command
output when changing results, figures, or manuscript claims.
