from __future__ import annotations

import hashlib
from pathlib import Path

from insightpilot.analytics.dbt_runner import run_dbt_build
from insightpilot.analytics.database import connect_database
from insightpilot.dashboard import load_dashboard_data, load_property_history
from insightpilot.data.generator import generate_dataset


def _built_database(tmp_path: Path) -> Path:
    data_dir = tmp_path / "data"
    database_path = tmp_path / "insightpilot.duckdb"
    generate_dataset(data_dir)
    run_dbt_build(data_dir, database_path)
    return database_path


def test_built_database_can_be_opened_read_only(tmp_path: Path) -> None:
    database_path = _built_database(tmp_path)
    with connect_database(database_path, read_only=True) as database:
        assert database.query("SELECT COUNT(*) AS count FROM portfolio_kpis")[0]["count"] == 6
        assert database.engine == "duckdb"


def test_governed_kpi_tables_have_expected_columns(tmp_path: Path) -> None:
    database_path = _built_database(tmp_path)
    with connect_database(database_path, read_only=True) as database:
        portfolio = database.query("SELECT * FROM portfolio_kpis LIMIT 0")
        property_monthly = database.query("SELECT * FROM property_monthly_metrics LIMIT 0")
    assert portfolio == []
    assert property_monthly == []
    with connect_database(database_path, read_only=True) as database:
        portfolio_columns = [row["column_name"] for row in database.query(
            "SELECT column_name FROM information_schema.columns WHERE table_name = 'portfolio_kpis' ORDER BY ordinal_position"
        )]
        property_columns = [row["column_name"] for row in database.query(
            "SELECT column_name FROM information_schema.columns WHERE table_name = 'property_monthly_metrics' ORDER BY ordinal_position"
        )]
    assert {
        "month", "active_properties", "occupancy_rate", "rent_collected",
        "net_operating_income", "rent_collection_rate",
    } <= set(portfolio_columns)
    assert {
        "property_id", "month", "occupancy_rate", "rent_collected",
        "holding_cost", "total_operating_cost", "net_operating_income",
        "rent_collection_rate",
    } <= set(property_columns)


def test_dashboard_helpers_return_rows_and_fixed_june_values(tmp_path: Path, monkeypatch) -> None:
    database_path = _built_database(tmp_path)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    payload = load_dashboard_data(database_path)
    assert len(payload["kpis"]) == 6
    june = payload["kpis"][-1]
    assert june["month"] == "2026-06"
    assert june["active_properties"] == 24
    assert june["occupancy_rate"] == 0.9309
    assert june["rent_collection_rate"] == 0.9216
    assert june["rent_collected"] == 36875.66
    assert june["net_operating_income"] == 16069.62
    history = load_property_history("PROP-011", database_path)
    assert len(history) == 6
    assert history[-1]["month"] == "2026-06"


def test_dashboard_data_access_does_not_write_to_database(tmp_path: Path, monkeypatch) -> None:
    database_path = _built_database(tmp_path)
    before = hashlib.sha256(database_path.read_bytes()).hexdigest()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    load_dashboard_data(database_path)
    load_property_history("PROP-003", database_path)
    after = hashlib.sha256(database_path.read_bytes()).hexdigest()
    assert after == before


def test_dashboard_source_has_no_agent_or_write_operations() -> None:
    source = Path("app/traditional_dashboard.py").read_text(encoding="utf-8")
    helper_source = Path("src/insightpilot/dashboard.py").read_text(encoding="utf-8")
    assert "OPENAI_API_KEY" not in source
    assert "openai" not in source.lower()
    assert "INSERT INTO" not in helper_source.upper()
    assert "CREATE TABLE" not in helper_source.upper()
    assert "DROP TABLE" not in helper_source.upper()
