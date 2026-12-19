# InsightPilot Agentic Analytics — Student Workshop

This repository starts with a working traditional analytics baseline. Participants will later extend it with monitoring, read-only tools, tool calling, agent evaluation, and human feedback. The completed instructor agent, Langflow workflow, RAG implementation, and instructor-only solution are intentionally not included.

## Learning progression

Traditional analytics:

```text
synthetic data → dbt → DuckDB → DBeaver → read-only dashboard
```

Agentic analytics later:

```text
dashboard → monitoring → tools → tool calling → agent → evaluations
```

The traditional dashboard requires no API key.

## Beginner setup

Run every command from the repository root, `insightpilot-agentic-analytics-workshop`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,ui]'
```

The normal setup installs dbt because `dbt-core>=1.9,<1.12` and `dbt-duckdb>=1.9,<1.12` are required project dependencies. The upper bound keeps the workshop on the dbt release line that does not pull the dbt 1.12 experimental parser package. Verify that the virtual environment is active and that dbt is available from it:

```bash
which python
which dbt
dbt --version
python -m pip show dbt-duckdb
```

`which python` and `which dbt` should resolve inside this repository's `.venv/bin/` directory. In particular, `.venv/bin/dbt` must exist before running the dbt targets; the project never falls back to a global dbt executable.

## Build the traditional baseline

Generate the fixed synthetic inputs:

```bash
make generate
```

Build the governed staging, intermediate, and mart models in DuckDB:

```bash
make dbt-build
```

Run dbt's schema and SQL tests:

```bash
make dbt-test
```

Run the Python tests as well:

```bash
make test
```

The database is written to `data/generated/insightpilot.duckdb`. The generated data is deterministic: the default seed, 24 properties, six months, and three known June scenarios are fixed for the code-along.

## Explore the dbt lineage graph

Generate dbt documentation and start the local docs server:

```bash
dbt docs generate --project-dir dbt --profiles-dir dbt
dbt docs serve --project-dir dbt --profiles-dir dbt --port 8080
```

Or use:

```bash
make dbt-docs
```

Open the URL printed by dbt, usually `http://localhost:8080`, then choose the lineage/graph view. The graph shows the seed inputs flowing through staging, the property-monthly intermediate model, and the portfolio/property marts. Stop the server with `Ctrl-C`.

## Open the read-only dashboard

Start the traditional dashboard after the dbt build:

```bash
make dashboard
```

This runs `python -m streamlit run app/traditional_dashboard.py`. It displays the latest portfolio month, active properties, occupancy, rent collection, rent collected, NOI, monthly trends, and selectable property history. It reads governed DuckDB views in read-only mode and does not use `OPENAI_API_KEY`.

If the database is missing or the dbt build has not completed, the dashboard shows a clear setup message. Run `make generate` and `make dbt-build`, then refresh.

## Connect with DBeaver

1. Open DBeaver and create a new **DuckDB** connection.
2. Set the database file to the absolute path ending in `data/generated/insightpilot.duckdb`.
3. Keep the connection read-only if your DBeaver version provides that option.
4. Open a SQL editor and run:

```sql
SELECT *
FROM portfolio_kpis
ORDER BY month;
```

For property history, run:

```sql
SELECT *
FROM property_monthly_metrics
WHERE property_id = 'PROP-011'
ORDER BY month;
```

Compare the June 2026 row in DBeaver with the latest KPI cards in the dashboard. Then select `PROP-011` in the dashboard and compare its six monthly rows with the second query. The values should agree because both views are reading the same dbt-built DuckDB database.

## Workshop boundary

The traditional baseline is implemented so participants can start from real outputs. The following remain workshop exercises and are not implemented here: anomaly monitoring, the allow-listed tool layer, arbitrary-SQL prevention beyond the dashboard's fixed queries, OpenAI provider integration, Langflow, RAG, unstructured retrieval, and the instructor agent solution.

Use only the supplied synthetic data. Never paste production tenant, financial, personal, authentication, or other confidential data into a hosted model or workshop chat. Human approval remains mandatory for operational decisions. See [`SECURITY.md`](SECURITY.md) and the materials under [`workshop/`](workshop/).
