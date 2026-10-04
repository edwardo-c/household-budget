from pathlib import Path
import duckdb
from household_budget.config import SQL_VIEWS_DIR, SQL_TABLES_DIR


from config import FilePaths

def get_conn(
        db_path: Path = FilePaths.DB_PATH
    ) -> duckdb.DuckDBPyConnection:
    return duckdb.connect(db_path)

# ===================================















def init_sql_views(
        conn: duckdb.DuckDBPyConnection,
        sql_views_dir: Path = SQL_VIEWS_DIR
    ) -> None:
    """Initialize .sql in sql views dir"""
    for p in sql_views_dir.glob('*.sql'):
        conn.execute(p.read_text(encoding='utf-8'))

def init_sql_tables(
        conn: duckdb.DuckDBPyConnection,
        sql_views_dir: Path = SQL_TABLES_DIR
    ) -> None:
    """Initialize .sql in sql tables dir"""
    for p in sql_views_dir.glob('*.sql'):
        conn.execute(p.read_text(encoding='utf-8'))


def create_merchant(
    conn: duckdb.DuckDBPyConnection,
    merchant_name: str,
    category_name: str,
) -> None:
    """Create a merchant and assign it to an existing category."""

    conn.execute(
        """
        INSERT INTO merchants (
            merchant_name,
            category_id
        )
        SELECT
            ?,
            category_id
        FROM categories
        WHERE category_name = ?
        """,
        [merchant_name, category_name],
    )

def resolve_merchant(
    conn: duckdb.DuckDBPyConnection,
    merchant_description: str,
    merchant_name: str,
) -> None:
    """Map a bank merchant description to an existing merchant."""

    conn.execute(
        """
        INSERT INTO merchant_xref (
            merchant_description,
            merchant_id
        )
        SELECT
            ?,
            merchant_id
        FROM merchants
        WHERE merchant_name = ?
        """,
        [merchant_description, merchant_name],
    )
