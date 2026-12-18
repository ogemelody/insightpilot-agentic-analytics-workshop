"""Small DuckDB/SQLite adapter used by the exercises."""
from __future__ import annotations
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

@dataclass
class AnalyticsDatabase:
    connection: Any
    engine: str
    def execute(self, sql: str, parameters: Sequence[Any] = ()) -> Any: return self.connection.execute(sql, parameters)
    def executemany(self, sql: str, rows: Iterable[Sequence[Any]]) -> Any: return self.connection.executemany(sql, rows)
    def executescript(self, sql: str) -> None:
        if self.engine == "sqlite": self.connection.executescript(sql)
        else:
            for statement in (part.strip() for part in sql.split(";")):
                if statement: self.connection.execute(statement)
    def query(self, sql: str, parameters: Sequence[Any] = ()) -> list[dict[str, Any]]:
        cursor = self.connection.execute(sql, parameters)
        return [dict(zip([item[0] for item in cursor.description], row, strict=True)) for row in cursor.fetchall()]
    def commit(self) -> None: self.connection.commit()
    def close(self) -> None: self.connection.close()
    def __enter__(self) -> "AnalyticsDatabase": return self
    def __exit__(self, *_: object) -> None: self.close()

def connect_database(path: str | Path = "data/generated/insightpilot.duckdb", *, read_only: bool = False) -> AnalyticsDatabase:
    database_path = Path(path)
    if not read_only: database_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        import duckdb
        return AnalyticsDatabase(duckdb.connect(str(database_path), read_only=read_only), "duckdb")
    except ModuleNotFoundError:
        connection = sqlite3.connect(f"file:{database_path}?mode=ro" if read_only else database_path, uri=read_only)
        return AnalyticsDatabase(connection, "sqlite")
