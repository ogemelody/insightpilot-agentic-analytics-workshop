"""Run the project's dbt build from the active Python environment."""
from __future__ import annotations
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DBT_DIR = ROOT / "dbt"
DBT_NOT_FOUND_MESSAGE = (
    "dbt was not found in the active project environment. Activate .venv and "
    "install the project dependencies before running the dbt build."
)


def resolve_dbt_executable() -> Path:
    """Resolve dbt beside the Python interpreter running this project."""
    executable_name = "dbt.exe" if os.name == "nt" else "dbt"
    executable = Path(sys.executable).parent / executable_name
    if not executable.is_file():
        raise RuntimeError(DBT_NOT_FOUND_MESSAGE)
    return executable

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
    dbt_executable = resolve_dbt_executable()
    sync_seeds(data_dir)
    environment = os.environ.copy()
    environment["INSIGHTPILOT_DBT_DATABASE"] = str(Path(database_path).resolve())
    common = ["--project-dir", str(DBT_DIR), "--profiles-dir", str(DBT_DIR)]
    subprocess.run([str(dbt_executable), "seed", *common, "--full-refresh"], cwd=ROOT, env=environment, check=True)
    subprocess.run([str(dbt_executable), "build", *common], cwd=ROOT, env=environment, check=True)

def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--data-dir", default="data/generated"); parser.add_argument("--database", default="data/generated/insightpilot.duckdb"); args = parser.parse_args(); run_dbt_build(args.data_dir, args.database)

if __name__ == "__main__": main()
