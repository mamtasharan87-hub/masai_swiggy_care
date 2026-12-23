# Exploratory data findings

## Five-number summaries

| Column | Min | Q1 | Median | Q3 | Max | IQR outliers | Skew |
|---|---:|---:|---:|---:|---:|---:|---:|
| order_value_inr | 95.00 | 245.00 | 311.00 | 429.00 | 8874.00 | 410 | 12.594 |
| delivery_distance_km | 0.40 | 2.40 | 3.70 | 5.40 | 14.00 | 105 | 1.065 |
| actual_delivery_min | 13.00 | 39.00 | 49.00 | 59.00 | 290.00 | 105 | 2.599 |
| restaurant_rating | 2.50 | 3.80 | 4.10 | 4.40 | 5.00 | 23 | -0.144 |

`order_value_inr` is most skewed (absolute skew 12.594), because a small upper tail stretches far beyond the central distribution.

## Numeric correlation with refund_requested

| Numeric column | Correlation |
|---|---:|
| actual_delivery_min | 0.3323 |
| restaurant_rating | -0.1200 |
| order_hour | 0.0784 |
| items_count | 0.0503 |
| avg_order_value_inr | 0.0366 |
| orders_last_90d | -0.0364 |
| customer_tenure_days | -0.0175 |
| delivery_distance_km | 0.0161 |
| promised_eta_min | 0.0143 |
| customer_age | -0.0072 |
| order_value_inr | 0.0032 |

## Refund rate by group

### city_tier

| Group | Orders | Refund requests | Refund rate |
|---|---:|---:|---:|
| Metro | 3183 | 320 | 10.05% |
| Tier-2 | 817 | 107 | 13.10% |

### payment_mode

| Group | Orders | Refund requests | Refund rate |
|---|---:|---:|---:|
| Card | 743 | 80 | 10.77% |
| Cash on Delivery | 694 | 84 | 12.10% |
| UPI | 2157 | 217 | 10.06% |
| Wallet | 406 | 46 | 11.33% |

### weather

| Group | Orders | Refund requests | Refund rate |
|---|---:|---:|---:|
| Clear | 3230 | 314 | 9.72% |
| Rain | 770 | 113 | 14.68% |
