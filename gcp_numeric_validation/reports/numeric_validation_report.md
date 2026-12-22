# Numeric Data Validation Report

## Dataset overview

- File: `data/data.csv`
- Rows: **124,275**
- Columns: **15**
- Data file inspected and notebook executed end-to-end.

## Columns and types

- `Resource ID` — `object`
- `Service Name` — `object`
- `Usage Quantity` — `float64`
- `Usage Unit` — `object`
- `Region / Zone` — `object`
- `CPU Utilization (%)` — `float64`
- `Memory Utilization (%)` — `float64`
- `Network Inbound Data (Bytes)` — `float64`
- `Network Outbound Data (Bytes)` — `float64`
- `Usage Start Date` — `object`
- `Usage End Date` — `object`
- `Cost per Quantity ($)` — `float64`
- `Unrounded Cost ($)` — `float64`
- `Rounded Cost ($)` — `int64`
- `Total Cost (INR)` — `int64`

## Numeric fields stored as text

No object/string columns contained parseable numeric values in this dataset.

## Missing values

- Total missing cells: **0**.
- Every column has zero missing values.

## Numeric summary

| Column | Max | Mean | Median | Zero count |
|---|---:|---:|---:|---:|
| `Usage Quantity` | 1,699 | 281.14 | 129 | 0 |
| `CPU Utilization (%)` | 100 | 50.0445 | 50.12 | 11 |
| `Memory Utilization (%)` | 100 | 50.0098 | 49.93 | 3 |
| `Network Inbound Data (Bytes)` | 9.99983e+11 | 4.99958e+11 | 4.99724e+11 | 0 |
| `Network Outbound Data (Bytes)` | 1.00086e+12 | 5.00458e+11 | 5.00194e+11 | 0 |
| `Cost per Quantity ($)` | 9.9999 | 5.0566 | 5.0542 | 0 |
| `Unrounded Cost ($)` | 13,990.8 | 1,419.92 | 557.242 | 0 |
| `Rounded Cost ($)` | 13,991 | 1,419.92 | 557 | 13 |
| `Total Cost (INR)` | 1.16125e+06 | 117,853 | 46,231 | 13 |

## IQR outlier checks

Outliers are values below Q1 − 1.5×IQR or above Q3 + 1.5×IQR. Counts are per column; a row may be counted in multiple columns.

| Column | Lower fence | Upper fence | Outliers |
|---|---:|---:|---:|
| `Usage Quantity` | -579.424 | 1,110.85 | 70 |
| `CPU Utilization (%)` | -50.5475 | 150.553 | 0 |
| `Memory Utilization (%)` | -50.325 | 150.435 | 0 |
| `Network Inbound Data (Bytes)` | -5.02166e+11 | 1.50114e+12 | 0 |
| `Network Outbound Data (Bytes)` | -5.01639e+11 | 1.5016e+12 | 0 |
| `Cost per Quantity ($)` | -4.89683 | 15.0106 | 0 |
| `Unrounded Cost ($)` | -2,398.29 | 4,504.23 | 11,332 |
| `Rounded Cost ($)` | -2,399 | 4,505 | 11,323 |
| `Total Cost (INR)` | -199,117 | 373,915 | 11,323 |

## CPU and memory percentage validation


## CPU and memory percentage validation

Missing values are included in the PASS/FAIL validation.

| Column | Minimum | Maximum | Outside 0–100 | Missing | Result |
|---|---:|---:|---:|---:|---|
| `CPU Utilization (%)` | 0.00 | 100.00 | 0 | 0 | **PASS** |
| `Memory Utilization (%)` | 0.00 | 100.00 | 0 | 0 | **PASS** |

Both columns contain no missing values or out-of-range values.


## Cost formula verification

Formula checked independently for each row:

`Usage Quantity × Cost per Quantity ($) = Unrounded Cost ($)`

Tolerance: **$0.01**; a mismatch is a row where the absolute difference exceeds $0.01.

- Rows checked: **124,275**.
- Mismatches: **0**.
- Maximum absolute difference: **$0.0000000500**.
- Result: **PASS** for the unrounded cost formula.
- Mismatch output: `outputs/cost_mismatches.csv` (0 rows; header-only when no mismatches).

`Rounded Cost ($)` is stored as whole dollars. Comparing it to the unrounded product with a one-cent tolerance flags expected rounding differences, so it is not used as the exact-value comparison field. In this dataset, 121,748 rows differ from the raw product by more than $0.01 when compared with `Rounded Cost ($)`.

## Overall conclusion

- Dataset has no missing values.
- Numeric fields are already represented with numeric dtypes; no numeric-looking text fields were detected.
- CPU and memory utilization values all fall within the required 0–100 range.
- The unrounded cost formula passes the $0.01 tolerance check.
- IQR outliers are present in `Usage Quantity`, `Unrounded Cost ($)`, `Rounded Cost ($)`, and `Total Cost (INR)`; these are statistical flags for review, not automatically invalid records.


## Additional reviewer-requested validations

### Rounded Cost ($) versus Unrounded Cost ($)
- 
### Rounded Cost ($) versus Unrounded Cost ($)

- Compared all 124,275 rows against nearest-whole-dollar rounding using pandas round-half-to-even semantics.
- Mismatch count: **2**.
- Both mismatches are half-dollar tie cases:
  - $3,613.50 was stored as $3,613, whereas ties-to-even gives $3,614.
  - $3,838.50 was stored as $3,839, whereas ties-to-even gives $3,838.
- These differences occur because the upstream data producer may use a different rounding convention for exact half-dollar values.
- The upstream rounding convention needs confirmation.
- Original dataset values have not been modified. Both mismatches are documented for review.


### Zero rounded cost investigation
- 13 rows have zero Rounded Cost ($) and/or Total Cost (INR); all 13 have both fields equal to zero.
- Their underlying Unrounded Cost ($) values range from $0.1382 to $0.4893, all below $0.50. These zero amounts are consistent with rounding to the nearest whole dollar. The INR zeros follow from the rounded USD amount being zero.

### Date validation
- Parsed both usage date columns as datetimes: parse failures = 0.
- Rows where Usage End Date is earlier than Usage Start Date: **0**.
- Rule: `Usage End Date >= Usage Start Date`.

### Negative quantities and prices
- Negative Usage Quantity values: **0**.
- Negative Cost per Quantity ($) values: **0**.
- No negative values were observed in either field. Keep the validation in place for future loads. If future negative entries represent credits/refunds/reversals, preserve and classify them rather than silently removing them; if the feed is charges-only, flag them for review.
