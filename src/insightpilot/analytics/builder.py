"""Load fixed CSV inputs into raw tables and materialize the starter models."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path
from typing import Any
from .database import AnalyticsDatabase, connect_database

ROOT = Path(__file__).resolve().parents[3]
PROPERTY_COLUMNS = ("property_id","property_name","city","asset_type","bedrooms","acquisition_date","acquisition_cost","monthly_rent_target","monthly_holding_cost")
PERFORMANCE_COLUMNS = ("performance_id","property_id","month","occupancy_rate","rent_target","rent_collected","maintenance_cost","management_cost","taxes_insurance")

def _read(path: Path, columns: tuple[str, ...]) -> list[tuple[Any, ...]]:
    with path.open(newline="", encoding="utf-8") as handle: records = list(csv.DictReader(handle))
    if not records or set(columns) - set(records[0]): raise ValueError(f"{path} is missing required columns")
    return [tuple(row[c] for c in columns) for row in records]

def build_analytics(data_dir: str | Path = "data/generated", database_path: str | Path = "data/generated/insightpilot.duckdb", *, engine: str = "python") -> dict[str, Any]:
    if engine not in {"python", "auto"}: raise ValueError("student build supports the offline python path")
    with connect_database(database_path) as db:
        db.executescript("DROP TABLE IF EXISTS raw_monthly_performance; DROP TABLE IF EXISTS raw_properties; CREATE TABLE raw_properties (property_id VARCHAR, property_name VARCHAR, city VARCHAR, asset_type VARCHAR, bedrooms INTEGER, acquisition_date VARCHAR, acquisition_cost DOUBLE, monthly_rent_target DOUBLE, monthly_holding_cost DOUBLE); CREATE TABLE raw_monthly_performance (performance_id VARCHAR, property_id VARCHAR, month VARCHAR, occupancy_rate DOUBLE, rent_target DOUBLE, rent_collected DOUBLE, maintenance_cost DOUBLE, management_cost DOUBLE, taxes_insurance DOUBLE);")
        props, perf = _read(Path(data_dir) / "properties.csv", PROPERTY_COLUMNS), _read(Path(data_dir) / "monthly_performance.csv", PERFORMANCE_COLUMNS)
        db.executemany("INSERT INTO raw_properties VALUES (?,?,?,?,?,?,?,?,?)", props)
        db.executemany("INSERT INTO raw_monthly_performance VALUES (?,?,?,?,?,?,?,?,?)", perf)
        for model in ("property_monthly_metrics.sql", "property_profitability.sql", "portfolio_kpis.sql"):
            db.executescript((ROOT / "sql" / "models" / model).read_text(encoding="utf-8"))
        db.commit()
    return {"engine": "python", "properties_loaded": len(props), "performance_rows_loaded": len(perf)}

def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--data-dir", default="data/generated"); parser.add_argument("--database", default="data/generated/insightpilot.duckdb"); parser.add_argument("--engine", default="python"); args = parser.parse_args(); print(json.dumps(build_analytics(args.data_dir, args.database, engine=args.engine)))
if __name__ == "__main__": main()
