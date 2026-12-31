# Testing

Follow the [standalone setup](../verification.md) to install the locked SDK,
development dependencies and prepare the complete public reference. From the
standalone root run

```bash
.venv/bin/python -I -m pytest tests/ --cov=src --cov-fail-under=90
```

The full suite uses real files and computations. The [monorepo checklist](../monorepo-verification.md)
covers verification from the Template checkout.
