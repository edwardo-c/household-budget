import pandas as pd
import duckdb

from pathlib import Path

from household_budget.config import DATA_DIR

def validate_file_exists(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Unable to find file:\n{path}"
        )

def register_chase_credit_card_account(
    conn: duckdb.DuckDBPyConnection,
    path: Path,
    register_as: str
) -> None:
    """Read a chase 5701 csv and register it in duckdb"""
    validate_file_exists(path)

    df = conn.read_csv(
        path_or_buffer=path,
        columns={
            "Transaction Date": "DATE",
            "Post Date": "DATE",
            "Description": "VARCHAR",
            "Category": "VARCHAR",
            "Type": "VARCHAR",
            "Amount": "DOUBLE",
            "Memo": "VARCHAR",
        },
    ).df()

    conn.register(register_as, df)

def register_amex_credit_card_account(
    conn: duckdb.DuckDBPyConnection,
    path: Path,
    register_as: str
) -> None:
    """Read an amex CSV and register it in duckdb."""

    validate_file_exists(path)

    df = conn.read_csv(
        path_or_buffer=path,
        columns={
            "Date": "DATE",
            "Description": "VARCHAR",
            "Amount": "DOUBLE",
            "Extended Details": "VARCHAR",
            "Appears On Your Statement As": "VARCHAR",
            "Address": "VARCHAR",
            "City/State": "VARCHAR",
            "Zip Code": "VARCHAR",
            "Country": "VARCHAR",
            "Reference": "VARCHAR",
            "Category": "VARCHAR",
        },
    ).df()

    conn.register(register_as, df)

def register_chase_checking_account(
    conn: duckdb.DuckDBPyConnection,
    path: Path,
    register_as: str
) -> None:
    """Read the chase checking account CSV and register it in DuckDB."""

    validate_file_exists(path)

    df = conn.read_csv(
        path_or_buffer=path,
        columns={
            "Details": "VARCHAR",
            "Posting Date": "DATE",
            "Description": "VARCHAR",
            "Amount": "DOUBLE",
            "Type": "VARCHAR",
            "Balance": "DOUBLE",
            "Check or Slip #": "VARCHAR",
        },
        na_values=["", " "]
    ).df()

    conn.register(register_as, df)

def register_raw_data(
    conn: duckdb.DuckDBPyConnection,
    data_dir: Path = DATA_DIR,
) -> None:
    register_chase_credit_card_account(
        conn=conn,
        path=data_dir / "chase_5701.csv",
        register_as="raw_chase_5701",
    )

    register_amex_credit_card_account(
        conn=conn,
        path=data_dir / "amex_3003.csv",
        register_as="raw_amex_3003",
    )

    register_chase_checking_account(
        conn=conn,
        path=data_dir / "chase_1615.csv",
        register_as="raw_chase_checking",
    )