# Data audit

Raw shape: **4080 rows x 21 columns**. Fully duplicated rows: **80**.

## Column types and missing values

| Column | dtype | missing |
|---|---:|---:|
| order_id | object | 0 |
| customer_id | object | 0 |
| order_date | object | 0 |
| order_hour | int64 | 0 |
| city | object | 0 |
| city_tier | object | 0 |
| cuisine_category | object | 0 |
| membership_level | object | 0 |
| payment_mode | object | 0 |
| weather | object | 0 |
| items_count | int64 | 0 |
| order_value_inr | int64 | 0 |
| delivery_distance_km | float64 | 0 |
| promised_eta_min | int64 | 0 |
| actual_delivery_min | int64 | 0 |
| restaurant_rating | float64 | 169 |
| customer_age | float64 | 195 |
| customer_tenure_days | int64 | 0 |
| orders_last_90d | int64 | 0 |
| avg_order_value_inr | int64 | 0 |
| refund_requested | int64 | 0 |

## Numeric summary

|       |   order_hour |   items_count |   order_value_inr |   delivery_distance_km |   promised_eta_min |   actual_delivery_min |   restaurant_rating |   customer_age |   customer_tenure_days |   orders_last_90d |   avg_order_value_inr |   refund_requested |
|:------|-------------:|--------------:|------------------:|-----------------------:|-------------------:|----------------------:|--------------------:|---------------:|-----------------------:|------------------:|----------------------:|-------------------:|
| count |     4080     |      4080     |          4080     |               4080     |           4080     |              4080     |            3911     |       3885     |               4080     |          4080     |              4080     |           4080     |
| mean  |       17.283 |         3.589 |           397.344 |                  4.132 |             36.512 |                50.958 |               4.084 |         40.798 |                557.574 |            10.913 |               370.72  |              0.107 |
| std   |        3.78  |         1.584 |           370.4   |                  2.369 |              9.917 |                18.84  |               0.492 |         13.889 |                293.422 |             5.775 |               184.174 |              0.309 |
| min   |       10     |         1     |            95     |                  0.4   |             15     |                13     |               2.5   |         18     |                  3     |             1     |               156     |              0     |
| 25%   |       14     |         2     |           244.75  |                  2.4   |             29     |                39     |               3.7   |         28     |                417.75  |             5     |               262     |              0     |
| 50%   |       18     |         3     |           312     |                  3.7   |             35     |                49     |               4.1   |         41     |                588     |            13     |               298.5   |              0     |
| 75%   |       20     |         5     |           430     |                  5.4   |             42     |                59     |               4.4   |         53     |                755     |            15     |               355     |              0     |
| max   |       23     |         9     |          8874     |                 14     |             80     |               290     |               5     |         65     |               1309     |            22     |               963     |              1     |

## Cleaning decisions

Exact duplicate records are removed, keeping their first occurrence. Dates are parsed with the explicit `%d-%m-%Y` format. Missing restaurant ratings are filled with the raw non-missing median because ratings are bounded and may be skewed; missing customer ages are filled with the non-missing median because age is numeric and a median is robust to extremes. Both statistics are computed over all rows by design, a known simplification shared with the segmentation statistics.

Order values outside the 1.5 x IQR fences are marked in `is_high_value_order`, not deleted: the target cohort includes legitimate high-value orders and the injected extremes must remain auditable. The IQR rule intentionally flags around 10% of records, not just the eight injected extremes.

Distance-band edges are [-inf, 2, 5, 8, 11, inf]; the infinite end fences cover all observed distances. Membership codes are Basic=0, Silver=1, Gold=2. Alphabetical encoding would put Basic, Gold, Silver in order and therefore misrepresent the rank; the explicit mapping preserves the business ordering.

Scaling is not performed in feature construction. Modelling fits scalers on its training folds only, preventing test-set leakage; cleaning and segmentation summaries are computed on all rows as a known simplification required by this exercise.

## Cleaned data checks

- Rows: 4000
- Missing cells: 0
- Duplicate order IDs: 0
- High-value IQR flags: 410