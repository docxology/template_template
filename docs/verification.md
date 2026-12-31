# Standalone verification

Run the following checks from the root of this standalone checkout. The
[monorepo checklist](monorepo-verification.md) covers pipeline stages, figure
generation and metric injection in the separate Template repository.

## Prepare the environment

Use the Python version in [`.python-version`](../.python-version) and install
`uv`. The lock selects the published SDK wheel declared in
[`pyproject.toml`](../pyproject.toml). The test bootstrap binds the local
package after loading that SDK, so the sync omits an editable project install.

```bash
uv sync --locked --extra dev --no-install-project
.venv/bin/python -I -m unittest discover -s .github/checks -p 'test_standalone.py'
```

This check covers the standalone documentation, metadata and workflow
contracts.

## Run the full suite

Have the preparation harness provide all three
[public reference inputs](../README.md#standalone-complete-source-data).

- `TEMPLATE_PUBLIC_REFERENCE_ROOT` points to a separate clean, complete
  `docxology/template` checkout with native Git metadata, the matching SDK
  version, all public exemplars and the initialized pinned Kmyth submodule.
- `TEMPLATE_PUBLIC_REFERENCE_COMMIT` is the independently approved full
  commit ID for that checkout.
- `TEMPLATE_PUBLIC_REFERENCE_FINGERPRINT` is the corresponding independently
  admitted source fingerprint. Do not derive approval from the checkout
  being tested.

Keep this reference off the import path. With these inputs available, run

```bash
.venv/bin/python -I -m pytest tests/ --cov=src --cov-fail-under=90
```

This runs the full project suite, including real metadata, figure and metric
checks. Missing or changed inputs block acceptance. Record the actual test
result and coverage. The short `run.sh` command assumes a prepared interpreter
and does not request a coverage report.

## Hosted workflows

[CI](../.github/workflows/ci.yml) runs on pull requests, pushes to `main`
and manual dispatch. Set the repository variables
`TEMPLATE_PUBLIC_REFERENCE_COMMIT` and `TEMPLATE_PUBLIC_REFERENCE_FINGERPRINT`
to the approved pair for the SDK release. CI checks out that exact public
commit with its submodule beside the project and sets the root path for
the suite. It fails if the identifiers are absent or malformed. An SDK
import alone cannot satisfy the full suite.

[Manuscript validation](../.github/workflows/manuscript-validation.yml)
uses the same triggers. It renders the configured Markdown sources to a
temporary directory and checks the render manifest. Published web and
PDF artifacts require the separate monorepo rendering workflow.
