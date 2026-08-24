import json
import sqlite3
from pathlib import Path

from config import DATABASE_PATH


class DatabaseService:
    def __init__(self, database_path: str = DATABASE_PATH) -> None:
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

    def create_table(self) -> None:
        with sqlite3.connect(self.database_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    text TEXT NOT NULL,
                    embedding TEXT NOT NULL
                )
                """
            )

    def clear_chunks(self) -> None:
        with sqlite3.connect(self.database_path) as connection:
            connection.execute("DELETE FROM chunks")

    def insert_chunks(self, chunks: list[dict]) -> None:
        rows = [
            (
                chunk["filename"],
                chunk["chunk_index"],
                chunk["text"],
                json.dumps(chunk["embedding"]),
            )
            for chunk in chunks
        ]

        with sqlite3.connect(self.database_path) as connection:
            connection.executemany(
                """
                INSERT INTO chunks (
                    filename,
                    chunk_index,
                    text,
                    embedding
                )
                VALUES (?, ?, ?, ?)
                """,
                rows,
            )

    def get_all_chunks(self) -> list[dict]:
        with sqlite3.connect(self.database_path) as connection:
            connection.row_factory = sqlite3.Row

            rows = connection.execute(
                """
                SELECT id, filename, chunk_index, text, embedding
                FROM chunks
                ORDER BY id
                """
            ).fetchall()

        return [
            {
                "id": row["id"],
                "filename": row["filename"],
                "chunk_index": row["chunk_index"],
                "text": row["text"],
                "embedding": json.loads(row["embedding"]),
            }
            for row in rows
        ]

    def count_chunks(self) -> int:
        with sqlite3.connect(self.database_path) as connection:
            result = connection.execute(
                "SELECT COUNT(*) FROM chunks"
            ).fetchone()

        return int(result[0])

    def has_chunks(self) -> bool:
        return self.count_chunks() > 0