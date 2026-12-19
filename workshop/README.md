# Student learning path

| Time | Exercise | Deliverable |
|---|---|---|
| 00:00–00:20 | 01 Data contract | quality observations |
| 00:20–01:00 | 02 Semantic metrics | verified KPI query and dbt model |
| 01:00–01:40 | 03 Monitoring | ranked findings with evidence |
| 01:40–02:20 | 04 Tool boundary | validated read-only tools |
| 02:20–03:00 | 05 Evaluation | answer scorer and feedback |
| 03:00–03:30 | 06 Decision brief | human-owned recommendation |

Start with `python -m insightpilot.data.generator`. Use `workshop/starter/analysis_tasks.py` as the small coding surface and `data/reference/output_contracts.json` as the interface contract. Do not copy a completed agent from another repository; the workshop is about making and defending the design choices.

The only required external model access is optional and should be used with synthetic data only. Exercises 1–3 and 6 can be completed without an API key.

## Traditional baseline setup

Run these commands from the repository root. dbt `>=1.9,<1.12` is installed as a required project dependency, and the dashboard is local and read-only:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,ui]'
which python
which dbt
dbt --version
make generate
make dbt-build
make dbt-test
make dashboard
```

Use DBeaver to open `data/generated/insightpilot.duckdb` and compare the governed views with the dashboard before beginning the agentic exercises.
