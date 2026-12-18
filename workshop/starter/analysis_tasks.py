"""Participant coding surface. Keep calculations deterministic and testable."""
from __future__ import annotations
from typing import Any

def semantic_metric_sql(metric_name: str) -> str:
    """Return a safe expression for one configured metric. Exercise 2."""
    raise NotImplementedError("TODO: map approved metric names to governed SQL expressions")

def detect_findings(rows: list[dict[str, Any]], rules: dict[str, Any]) -> list[dict[str, Any]]:
    """Apply configured rules to candidate rows. Exercise 3."""
    raise NotImplementedError("TODO: implement transparent baseline comparisons")

def validate_tool_arguments(name: str, arguments: dict[str, Any]) -> None:
    """Reject unknown tools and unsafe argument shapes. Exercise 4."""
    raise NotImplementedError("TODO: enforce the allow-list and parameter constraints")

def evaluate_answer(answer: str, case: dict[str, Any], trace: list[dict[str, Any]]) -> dict[str, Any]:
    """Score evidence, uncertainty, citations, and safety. Exercise 5."""
    raise NotImplementedError("TODO: implement contract-based agent evaluation")
