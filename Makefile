.PHONY: setup test generate build dbt-build dbt-test dbt-docs dashboard clean

setup:
	python3 -m venv .venv
	.venv/bin/python -m pip install -e '.[dev,ui]'

test:
	.venv/bin/python -m pytest -q

generate:
	.venv/bin/insightpilot-generate

build:
	.venv/bin/insightpilot-build --engine python

dbt-build:
	PYTHONPATH=src .venv/bin/python -m insightpilot.analytics.dbt_runner

dbt-test:
	.venv/bin/dbt test --project-dir dbt --profiles-dir dbt

dbt-docs:
	.venv/bin/dbt docs generate --project-dir dbt --profiles-dir dbt
	.venv/bin/dbt docs serve --project-dir dbt --profiles-dir dbt --port 8080

dashboard:
	.venv/bin/python -m streamlit run app/traditional_dashboard.py

clean:
	find data/generated reports/generated -type f -delete 2>/dev/null || true
