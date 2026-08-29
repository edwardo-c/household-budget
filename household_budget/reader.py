import pandas as pd
import duckdb

from pathlib import Path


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
    ).df()

    conn.register(register_as, df)
