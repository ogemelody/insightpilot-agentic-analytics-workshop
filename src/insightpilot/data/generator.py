"""Generate the fixed synthetic portfolio used by every workshop participant."""

from __future__ import annotations

import argparse
import csv
import json
import random
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any

from faker import Faker

DEFAULT_SEED = 20261219
DEFAULT_PROPERTY_COUNT = 24
MONTHS = ("2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06")
CITIES = ("Bochum", "Essen", "Dortmund", "Düsseldorf")
ASSET_TYPES = ("apartment", "townhouse", "studio")
ANOMALY_SCENARIOS: dict[str, dict[str, Any]] = {
    "PROP-003": {"type": "occupancy_drop", "month": "2026-06"},
    "PROP-007": {"type": "maintenance_spike", "month": "2026-06"},
    "PROP-011": {"type": "revenue_leakage", "month": "2026-06"},
}


@dataclass(frozen=True)
class DatasetManifest:
    seed: int
    property_count: int
    performance_row_count: int
    months: list[str]
    anomalies: dict[str, dict[str, Any]]


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def generate_dataset(output_dir: str | Path = "data/generated", *, seed: int = DEFAULT_SEED,
                     property_count: int = DEFAULT_PROPERTY_COUNT) -> DatasetManifest:
    """Write deterministic properties, monthly performance, and a manifest."""
    if property_count < 11:
        raise ValueError("property_count must be at least 11")
    destination = Path(output_dir)
    fake = Faker("en_GB")
    Faker.seed(seed)
    rng = random.Random(seed)
    properties: list[dict[str, Any]] = []
    for number in range(1, property_count + 1):
        asset_type = rng.choice(ASSET_TYPES)
        acquisition_cost = rng.randrange(120_000, 480_001, 5_000)
        properties.append({
            "property_id": f"PROP-{number:03d}", "property_name": f"{fake.street_name()} {asset_type.title()}",
            "city": rng.choice(CITIES), "asset_type": asset_type,
            "bedrooms": 1 if asset_type == "studio" else rng.randint(1, 4),
            "acquisition_date": fake.date_between(start_date=date(2017, 1, 1), end_date=date(2025, 12, 31)).isoformat(),
            "acquisition_cost": acquisition_cost,
            "monthly_rent_target": round(acquisition_cost * rng.uniform(0.0048, 0.0065), 2),
            "monthly_holding_cost": round(acquisition_cost * rng.uniform(0.0007, 0.0014), 2),
        })
    performance: list[dict[str, Any]] = []
    for prop in properties:
        target = float(prop["monthly_rent_target"])
        normal_occupancy = rng.uniform(0.88, 0.99)
        normal_maintenance = target * rng.uniform(0.06, 0.13)
        for month in MONTHS:
            occupancy = min(1.0, max(0.0, normal_occupancy + rng.uniform(-0.025, 0.025)))
            maintenance = normal_maintenance * rng.uniform(0.80, 1.20)
            collected = target * occupancy * rng.uniform(0.97, 1.01)
            scenario = ANOMALY_SCENARIOS.get(str(prop["property_id"]))
            if scenario and month == scenario["month"]:
                if scenario["type"] == "occupancy_drop": occupancy, collected = 0.42, target * 0.42
                elif scenario["type"] == "maintenance_spike": maintenance = normal_maintenance * 5.2
                elif scenario["type"] == "revenue_leakage": collected = target * occupancy * 0.58
            performance.append({
                "performance_id": f"{prop['property_id']}-{month}", "property_id": prop["property_id"], "month": month,
                "occupancy_rate": round(occupancy, 4), "rent_target": round(target, 2),
                "rent_collected": round(collected, 2), "maintenance_cost": round(maintenance, 2),
                "management_cost": round(target * 0.08, 2), "taxes_insurance": round(float(prop["acquisition_cost"]) * 0.0009, 2),
            })
    manifest = DatasetManifest(seed, len(properties), len(performance), list(MONTHS), ANOMALY_SCENARIOS)
    _write_csv(destination / "properties.csv", properties)
    _write_csv(destination / "monthly_performance.csv", performance)
    (destination / "reference_answers.json").write_text(json.dumps(asdict(manifest), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="data/generated")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--property-count", type=int, default=DEFAULT_PROPERTY_COUNT)
    args = parser.parse_args()
    print(json.dumps(asdict(generate_dataset(args.output_dir, seed=args.seed, property_count=args.property_count)), indent=2))


if __name__ == "__main__":
    main()
