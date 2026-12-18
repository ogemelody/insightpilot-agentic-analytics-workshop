from __future__ import annotations
import json
from pathlib import Path
import pytest
from insightpilot.data.generator import DEFAULT_PROPERTY_COUNT, MONTHS, generate_dataset

def test_generator_is_fixed_and_complete(tmp_path: Path) -> None:
    first = tmp_path / "one"; second = tmp_path / "two"
    a = generate_dataset(first); b = generate_dataset(second)
    assert a.property_count == DEFAULT_PROPERTY_COUNT
    assert a.performance_row_count == DEFAULT_PROPERTY_COUNT * len(MONTHS)
    assert (first / "properties.csv").read_bytes() == (second / "properties.csv").read_bytes()
    assert (first / "monthly_performance.csv").read_bytes() == (second / "monthly_performance.csv").read_bytes()
    assert set(a.anomalies) == {"PROP-003", "PROP-007", "PROP-011"}

def test_output_contract_is_present_and_solution_is_not_shipped() -> None:
    contract = json.loads(Path("data/reference/output_contracts.json").read_text())
    assert contract["tools"]["arbitrary_sql"] is False
    assert Path("workshop/starter/analysis_tasks.py").is_file()
    assert not Path("src/insightpilot/agent/runner.py").exists()

def test_starter_functions_are_explicitly_incomplete() -> None:
    from workshop.starter import analysis_tasks
    with pytest.raises(NotImplementedError): analysis_tasks.semantic_metric_sql("occupancy_rate")
    with pytest.raises(NotImplementedError): analysis_tasks.detect_findings([], {})
