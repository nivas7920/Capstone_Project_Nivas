import sqlite3
from contextlib import contextmanager
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).with_name("countries.db")


class CountryDatabaseManager:
    """CRUD operations on the countries table, keyed by country name."""

    def __init__(self, db_path=DEFAULT_DB_PATH):
        self.db_path = str(db_path)
        self._create_table()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _create_table(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS countries (
                    country_name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
            """)

    def create_country(self, country):
        """Insert a country dict. Raises sqlite3.IntegrityError if the name exists."""
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO countries (country_name, capital, population, area) VALUES (?, ?, ?, ?)",
                (country["country_name"], country["capital"], country["population"], country["area"]),
            )

    def get_all_countries(self):
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM countries ORDER BY country_name").fetchall()
        return [dict(row) for row in rows]

    def get_country(self, country_name):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM countries WHERE country_name = ?", (country_name,)
            ).fetchone()
        return dict(row) if row else None

    def update_country(self, country_name, capital, population, area):
        """Update an existing country. Returns False if it does not exist."""
        with self._connect() as conn:
            cursor = conn.execute(
                "UPDATE countries SET capital = ?, population = ?, area = ? WHERE country_name = ?",
                (capital, population, area, country_name),
            )
            return cursor.rowcount > 0

    def delete_country(self, country_name):
        """Delete a country. Returns False if it does not exist."""
        with self._connect() as conn:
            cursor = conn.execute(
                "DELETE FROM countries WHERE country_name = ?", (country_name,)
            )
            return cursor.rowcount > 0
