from pathlib import Path

class FilePaths:
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DB_PATH = PROJECT_ROOT / "data" / "db.duckdb"


DATA_DIR = Path(r"C:\Users\calle\OneDrive\Desktop\financial_data_sets")
SQL_VIEWS_DIR = Path(r"C:\Users\calle\household-budget\sql\views")
SQL_TABLES_DIR = Path(r"C:\Users\calle\household-budget\sql\tables")
