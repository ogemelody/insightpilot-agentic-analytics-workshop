# InsightPilot Agentic Analytics — Student Workshop

This repository is an intentionally incomplete code-along project. You will build an evidence-first analytics workflow during the workshop for a property portfolio.

The repository includes the deterministic data generator, database adapter, dbt project boundary, exercise briefs, starter files, and output contracts. It does **not** include the completed agent implementation.

## Setup

Requirements: Python 3.11+, Git, and optionally dbt-duckdb.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,dbt]'
python -m insightpilot.data.generator
python -m pytest -q
```

If dbt is unavailable, the exercises that use the database can use the offline Python build path:

```bash
python -m insightpilot.analytics.builder --engine python
```

With the `[dbt]` extra installed, `make dbt-build` copies the generated CSVs into the dbt seed boundary and runs the student project. The dbt models are intentionally incomplete and are the main implementation surface for Exercise 2.

Generated data and databases belong in `data/generated/` and are ignored by Git. The generator is deterministic: the default seed and property count must not be changed during the workshop.

## Suggested path

Read [`workshop/README.md`](workshop/README.md), then complete exercises `01` through `06` in order. Run the tests after each milestone. The tests intentionally check contracts, validation, and safety boundaries while leaving the core solution to participants.

## Safety and evaluation

Use only the supplied data from the workshop. Never paste production tenant, financial, personal, authentication, or other confidential data into a hosted model or workshop chat. Agent tools must be read-only and allow-listed; no arbitrary SQL, database writes, or operational side effects are permitted. Human approval remains mandatory for property, tenant, vendor, or payment decisions.

See [`SECURITY.md`](SECURITY.md), [`workshop/evaluation/scenario.md`](workshop/evaluation/scenario.md), and [`workshop/evaluation/rubric.md`](workshop/evaluation/rubric.md).
