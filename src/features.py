"""Feature construction shared by training, inference, and the API."""
from __future__ import annotations

import pandas as pd

DISTANCE_EDGES = [float("-inf"), 2, 5, 8, 11, float("inf")]
DISTANCE_LABELS = ["very_short", "short", "medium", "long", "very_long"]
MEMBERSHIP_ORDER = {"Basic": 0, "Silver": 1, "Gold": 2}
NOMINAL_COLUMNS = ["city_tier", "cuisine_category", "payment_mode", "weather"]


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add temporal, numeric, ordinal, binned, and one-hot features without scaling."""
    features = df.copy()
    dates = pd.to_datetime(features["order_date"], format="%d-%m-%Y", errors="coerce")
    if dates.isna().any():
        dates = dates.fillna(pd.to_datetime(features.loc[dates.isna(), "order_date"], errors="raise"))
    features["order_month"] = dates.dt.month.astype("int8")
    features["order_dayofweek"] = dates.dt.dayofweek.astype("int8")
    features["is_weekend"] = dates.dt.dayofweek.isin([5, 6]).astype(bool)
    features["delay_min"] = features["actual_delivery_min"] - features["promised_eta_min"]
    features["delay_ratio"] = features["delay_min"] / features["promised_eta_min"]
    features["value_per_item"] = features["order_value_inr"] / features["items_count"]
    features["distance_band"] = pd.cut(
        features["delivery_distance_km"], bins=DISTANCE_EDGES, labels=DISTANCE_LABELS,
        include_lowest=True,
    )
    features["membership_level_code"] = features["membership_level"].map(MEMBERSHIP_ORDER).astype("int8")
    features = pd.get_dummies(features, columns=NOMINAL_COLUMNS, dtype="int8")
    return features
