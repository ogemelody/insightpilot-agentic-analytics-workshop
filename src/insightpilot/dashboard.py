"""Read-only data access for the traditional Streamlit dashboard."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .analytics.database import connect_database

DEFAULT_DATABASE_PATH = Path("data/generated/insightpilot.duckdb")
PROPERTY_ID_PATTERN = re.compile(r"^PROP-\d{3}$")


class DashboardDataError(RuntimeError):
    """Raised when the dbt-built analytical database is not ready."""


def _ensure_ready(database_path: Path) -> None:
    if not database_path.is_file():
        raise DashboardDataError(
            f"Database not found at {database_path}. Run `make generate` and `make dbt-build` first."
        )


def _query(database_path: str | Path, sql: str, parameters: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    path = Path(database_path)
    _ensure_ready(path)
    try:
        with connect_database(path, read_only=True) as database:
            return database.query(sql, parameters)
    except Exception as exc:  # noqa: BLE001 - convert backend errors into a user-facing dashboard error
        raise DashboardDataError(
            "The analytical database is not ready. Run `make dbt-build` and try again."
        ) from exc


def load_portfolio_kpis(database_path: str | Path = DEFAULT_DATABASE_PATH) -> list[dict[str, Any]]:
    """Return governed monthly KPIs in chronological order."""
    return _query(database_path, "SELECT * FROM portfolio_kpis ORDER BY month")


def load_property_ids(database_path: str | Path = DEFAULT_DATABASE_PATH) -> list[str]:
    """Return properties available in the governed monthly metrics view."""
    rows = _query(database_path, "SELECT DISTINCT property_id FROM property_monthly_metrics ORDER BY property_id")
    return [str(row["property_id"]) for row in rows]


def load_property_history(
    property_id: str, database_path: str | Path = DEFAULT_DATABASE_PATH
) -> list[dict[str, Any]]:
    """Return one property's governed monthly history without writing to DuckDB."""
    if not PROPERTY_ID_PATTERN.fullmatch(property_id):
        raise ValueError("property_id must use the PROP-000 format")
    return _query(
        database_path,
        "SELECT * FROM property_monthly_metrics WHERE property_id = ? ORDER BY month",
        (property_id,),
    )


def load_dashboard_data(
    database_path: str | Path = DEFAULT_DATABASE_PATH,
) -> dict[str, Any]:
    """Load the dashboard's read-only data payload."""
    kpis = load_portfolio_kpis(database_path)
    properties = load_property_ids(database_path)
    return {"kpis": kpis, "property_ids": properties}
