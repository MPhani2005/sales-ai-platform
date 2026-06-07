from pathlib import Path

import pandas as pd

from pipeline.etl import merge_data

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SALES_DATA_CSV = DATA_DIR / "sales_data.csv"


def read_from_db(table_name: str) -> pd.DataFrame:
    """Return a DataFrame for the requested storage table.

    If a persisted CSV exists, load it. Otherwise fall back to merging
    the source CSV files.
    """
    if table_name != "sales_data":
        raise ValueError(f"Unknown table name: {table_name}")

    if SALES_DATA_CSV.exists():
        return pd.read_csv(SALES_DATA_CSV, parse_dates=["order_purchase_timestamp"])

    return merge_data()


def save_to_db(df: pd.DataFrame, table_name: str) -> None:
    """Persist a DataFrame to disk for the requested table."""
    if table_name != "sales_data":
        raise ValueError(f"Unknown table name: {table_name}")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(SALES_DATA_CSV, index=False)
