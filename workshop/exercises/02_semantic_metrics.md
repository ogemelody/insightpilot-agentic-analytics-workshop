# Exercise 02 — Inspect and validate the semantic layer

The traditional analytics baseline already contains the dbt staging, intermediate, and mart models. In this exercise, inspect and validate those models rather than rebuilding them from scratch.

Inspect the dbt project structure and trace the lineage:

```text
seed CSVs → staging views → property_monthly_metrics → portfolio_kpis/property_profitability
```

Read the definitions of `occupancy_rate`, `rent_collection_rate`, `net_operating_income`, and `holding_cost`. For each metric, identify its grain, denominator, currency, and accountable owner. Run the dbt tests, validate the KPI values in DBeaver, and compare the results with the traditional Streamlit dashboard.

Finish by explaining why governed arithmetic and business definitions belong in dbt/DuckDB rather than in an LLM: the calculations need to be reproducible, testable, auditable, and shared consistently across SQL clients and the dashboard.

Deliverable: a semantic-layer review note and one reproducible DBeaver validation query.
