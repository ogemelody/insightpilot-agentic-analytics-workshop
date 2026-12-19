from __future__ import annotations

import sys
import shutil
from pathlib import Path

import pytest

import insightpilot.analytics.dbt_runner as dbt_runner


def test_runner_resolves_dbt_next_to_active_python(monkeypatch, tmp_path: Path) -> None:
    python_path = tmp_path / "bin" / "python"
    python_path.parent.mkdir()
    python_path.touch()
    active_dbt = python_path.parent / "dbt"
    active_dbt.touch()
    global_dbt = tmp_path / "global" / "dbt"
    global_dbt.parent.mkdir()
    global_dbt.touch()

    monkeypatch.setattr(sys, "executable", str(python_path))
    monkeypatch.setattr(shutil, "which", lambda _: pytest.fail("global dbt lookup must not be used"))

    assert dbt_runner.resolve_dbt_executable() == active_dbt


def test_runner_fails_clearly_when_active_environment_has_no_dbt(monkeypatch, tmp_path: Path) -> None:
    python_path = tmp_path / "bin" / "python"
    python_path.parent.mkdir()
    python_path.touch()
    monkeypatch.setattr(sys, "executable", str(python_path))

    with pytest.raises(RuntimeError, match="dbt was not found in the active project environment"):
        dbt_runner.resolve_dbt_executable()
