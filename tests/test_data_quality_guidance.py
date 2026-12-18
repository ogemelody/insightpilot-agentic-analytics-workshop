from pathlib import Path

def test_exercises_and_safety_materials_exist() -> None:
    exercises = sorted(Path("workshop/exercises").glob("*.md"))
    assert [p.name[:2] for p in exercises] == ["01", "02", "03", "04", "05", "06"]
    assert all(p.stat().st_size > 250 for p in exercises)
    assert Path("SECURITY.md").stat().st_size > 300
    assert "human" in Path("workshop/evaluation/rubric.md").read_text().lower()
