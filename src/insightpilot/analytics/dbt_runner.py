"""Optional dbt entry point for participants who install dbt-duckdb."""
from __future__ import annotations
import argparse
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DBT_DIR = ROOT / "dbt"

def sync_seeds(data_dir: str | Path = "data/generated") -> list[Path]:
    source = Path(data_dir)
    seed_dir = DBT_DIR / "seeds"
    seed_dir.mkdir(parents=True, exist_ok=True)
    copied = []
    for name in ("properties.csv", "monthly_performance.csv"):
        origin = source / name
        if not origin.is_file(): raise FileNotFoundError(origin)
        destination = seed_dir / name
        shutil.copyfile(origin, destination)
        copied.append(destination)
    return copied

def run_dbt_build(data_dir: str | Path = "data/generated", database_path: str | Path = "data/generated/insightpilot.duckdb") -> None:
    if shutil.which("dbt") is None: raise RuntimeError("dbt is not installed; use the [dbt] extra or the Python fallback")
    sync_seeds(data_dir)
    environment = os.environ.copy()
    environment["INSIGHTPILOT_DBT_DATABASE"] = str(Path(database_path).resolve())
    common = ["--project-dir", str(DBT_DIR), "--profiles-dir", str(DBT_DIR)]
    subprocess.run(["dbt", "seed", *common, "--full-refresh"], cwd=ROOT, env=environment, check=True)
    subprocess.run(["dbt", "build", *common], cwd=ROOT, env=environment, check=True)

def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--data-dir", default="data/generated"); parser.add_argument("--database", default="data/generated/insightpilot.duckdb"); args = parser.parse_args(); run_dbt_build(args.data_dir, args.database)

if __name__ == "__main__": main()
