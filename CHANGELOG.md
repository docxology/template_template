# Changelog

All notable changes to `template_template` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Separate standalone and monorepo verification guides on case-insensitive
  filesystems and update their tracked references.
- Align CodeMeta with the intended 2.0.0 source version while preserving the
  historical deposit and stable concept DOI.
- Install the locked SDK and development dependencies on Python 3.15 in CI
  and prepare the independent public reference before running the full suite.
- Resolve standalone contributor, manuscript and tracked web-render links, and
  add checks for link resolution and tracked-tree inventory parity.
- Regenerate `.template-export.json` and `.template-publication-tree.json` from
  the current tracked tree so every non-inventory file is covered with current
  digests and modes.
- Point the vendored Compose build context and bind mount at the repository root
  so the Dockerfile's three dependency inputs are present, and match the image
  base to `.python-version`.

## [2.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
