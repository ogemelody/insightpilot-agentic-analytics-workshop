.PHONY: setup test generate build dbt-build clean

setup:
	python3 -m venv .venv
	.venv/bin/python -m pip install -e '.[dev,dbt]'

test:
	.venv/bin/python -m pytest -q

generate:
	.venv/bin/insightpilot-generate

build:
	.venv/bin/insightpilot-build --engine python

dbt-build:
	PYTHONPATH=src .venv/bin/python -m insightpilot.analytics.dbt_runner

clean:
	find data/generated reports/generated -type f -delete 2>/dev/null || true
