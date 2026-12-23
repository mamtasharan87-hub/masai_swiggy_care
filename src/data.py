"""Order and ticket loading, audit, and cleaning helpers."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def read_orders(path: str | Path) -> pd.DataFrame:
    """Read orders from a CSV file."""
    return pd.read_csv(path)


def read_tickets(path: str | Path) -> pd.DataFrame:
    """Read tickets from a CSV file."""
    return pd.read_csv(path)


def audit_orders(df: pd.DataFrame) -> dict:
    """Return raw order shape, dtypes, missing counts, duplicates, and numeric summary."""
    numeric = df.select_dtypes(include="number")
    return {
        "shape": df.shape,
        "dtypes": df.dtypes.astype(str),
        "missing": df.isna().sum(),
        "duplicate_rows": int(df.duplicated().sum()),
        "describe": numeric.describe(),
    }


def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Deduplicate orders, parse dates, impute missing values, and flag IQR outliers."""
    clean = df.drop_duplicates(keep="first").copy()
    clean["order_date"] = pd.to_datetime(clean["order_date"], format="%d-%m-%Y", errors="raise")
    clean["restaurant_rating"] = clean["restaurant_rating"].fillna(clean["restaurant_rating"].median())
    clean["customer_age"] = clean["customer_age"].fillna(clean["customer_age"].median())
    q1, q3 = clean["order_value_inr"].quantile([0.25, 0.75])
    upper = q3 + 1.5 * (q3 - q1)
    lower = q1 - 1.5 * (q3 - q1)
    clean["is_high_value_order"] = (
        (clean["order_value_inr"] < lower) | (clean["order_value_inr"] > upper)
    ).astype(bool)
    return clean.reset_index(drop=True)
