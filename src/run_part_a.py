"""Generate the Part A clean data, features, and reports."""
from pathlib import Path

import pandas as pd

from src.data import audit_orders, clean_orders, read_orders
from src.features import DISTANCE_EDGES, build_features

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DOCS = ROOT / "docs"
PROCESSED.mkdir(parents=True, exist_ok=True)
DOCS.mkdir(parents=True, exist_ok=True)

raw = read_orders(RAW / "orders.csv")
audit = audit_orders(raw)
lines = [
    "# Data audit",
    "",
    f"Raw shape: **{audit['shape'][0]} rows x {audit['shape'][1]} columns**. "
    f"Fully duplicated rows: **{audit['duplicate_rows']}**.",
    "",
    "## Column types and missing values",
    "",
    "| Column | dtype | missing |",
    "|---|---:|---:|",
]
for column in raw.columns:
    lines.append(f"| {column} | {audit['dtypes'][column]} | {audit['missing'][column]} |")
lines += ["", "## Numeric summary", "", audit["describe"].round(3).to_markdown(), ""]
lines += [
    "## Cleaning decisions",
    "",
    "Exact duplicate records are removed, keeping their first occurrence. Dates are parsed "
    "with the explicit `%d-%m-%Y` format. Missing restaurant ratings are filled with the "
    "raw non-missing median because ratings are bounded and may be skewed; missing customer "
    "ages are filled with the non-missing median because age is numeric and a median is "
    "robust to extremes. Both statistics are computed over all rows by design, a known "
    "simplification shared with the segmentation statistics.",
    "",
    "Order values outside the 1.5 x IQR fences are marked in `is_high_value_order`, not "
    "deleted: the target cohort includes legitimate high-value orders and the injected "
    "extremes must remain auditable. The IQR rule intentionally flags around 10% of records, "
    "not just the eight injected extremes.",
    "",
    f"Distance-band edges are {DISTANCE_EDGES}; the infinite end fences cover all observed "
    "distances. Membership codes are Basic=0, Silver=1, Gold=2. Alphabetical encoding "
    "would put Basic, Gold, Silver in order and therefore misrepresent the rank; the explicit "
    "mapping preserves the business ordering.",
    "",
    "Scaling is not performed in feature construction. Modelling fits scalers on its training "
    "folds only, preventing test-set leakage; cleaning and segmentation summaries are "
    "computed on all rows as a known simplification required by this exercise.",
    "",
    "## Cleaned data checks",
    "",
]
clean = clean_orders(raw)
lines += [
    f"- Rows: {len(clean)}",
    f"- Missing cells: {int(clean.isna().sum().sum())}",
    f"- Duplicate order IDs: {int(clean.order_id.duplicated().sum())}",
    f"- High-value IQR flags: {int(clean.is_high_value_order.sum())}",
]
clean.to_csv(PROCESSED / "orders_clean.csv", index=False)
features = build_features(clean)
features.to_csv(PROCESSED / "orders_features.csv", index=False)
(DOCS / "data_audit.md").write_text("\n".join(lines), encoding="utf-8")

metrics = ["order_value_inr", "delivery_distance_km", "actual_delivery_min", "restaurant_rating"]
eda = ["# Exploratory data findings", "", "## Five-number summaries", "",
       "| Column | Min | Q1 | Median | Q3 | Max | IQR outliers | Skew |",
       "|---|---:|---:|---:|---:|---:|---:|---:|"]
for column in metrics:
    q = clean[column].quantile([0, .25, .5, .75, 1])
    iqr = q.loc[.75] - q.loc[.25]
    count = int(((clean[column] < q.loc[.25] - 1.5 * iqr) |
                 (clean[column] > q.loc[.75] + 1.5 * iqr)).sum())
    eda.append(
        f"| {column} | {q.loc[0]:.2f} | {q.loc[.25]:.2f} | {q.loc[.5]:.2f} | "
        f"{q.loc[.75]:.2f} | {q.loc[1]:.2f} | {count} | {clean[column].skew():.3f} |"
    )
skews = clean[metrics].skew().abs()
most_skewed = skews.idxmax()
eda += [
    "",
    f"`{most_skewed}` is most skewed (absolute skew {skews[most_skewed]:.3f}), "
    "because a small upper tail stretches far beyond the central distribution.",
    "",
    "## Numeric correlation with refund_requested",
    "",
    "| Numeric column | Correlation |",
    "|---|---:|",
]
corr = clean.select_dtypes(include="number").corr()["refund_requested"].drop("refund_requested")
for name, value in corr.reindex(corr.abs().sort_values(ascending=False).index).items():
    eda.append(f"| {name} | {value:.4f} |")
eda += ["", "## Refund rate by group", ""]
for column in ["city_tier", "payment_mode", "weather"]:
    eda += [f"### {column}", "", "| Group | Orders | Refund requests | Refund rate |",
            "|---|---:|---:|---:|"]
    grouped = clean.groupby(column, observed=True)["refund_requested"].agg(["size", "sum", "mean"])
    for label, row in grouped.iterrows():
        eda.append(f"| {label} | {int(row['size'])} | {int(row['sum'])} | {row['mean']:.2%} |")
    eda.append("")
(DOCS / "eda_findings.md").write_text("\n".join(eda), encoding="utf-8")
print(f"clean={clean.shape}, features={features.shape}, refunds={int(clean.refund_requested.sum())}")
