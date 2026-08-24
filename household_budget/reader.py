from schemas import Col, Schema
import pandas as pd

def validate_cols(
        existing_cols: list[str], 
        cols: list[Col]
    ) -> None:
    for c in cols:
        if c.name not in existing_cols:
            raise KeyError(f"{c.name} not found in df")

def prep_df(
        df: pd.DataFrame, 
        schema: Schema
    ) -> pd.DataFrame:

    validate_cols(df.columns.to_list(), schema.expected_cols)
    df = df.rename(columns=schema.rename_map)
    # TODO: 
    # clean columns

def read_csv() -> pd.DataFrame:
    ...
