# Numeric Data Validation Report

## 1. Dataset Overview

- **File:** `gcp_numeric_validation/data/data.csv`
- **Rows:** 124,275
- **Columns:** 15
- **Notebook execution status:** To be confirmed after the final rerun following the data-path correction.

## 2. Columns and Data Types

| Column | Data Type |
|---|---|
| Resource ID | object |
| Service Name | object |
| Usage Quantity | float64 |
| Usage Unit | object |
| Region / Zone | object |
| CPU Utilization (%) | float64 |
| Memory Utilization (%) | float64 |
| Network Inbound Data (Bytes) | float64 |
| Network Outbound Data (Bytes) | float64 |
| Usage Start Date | object |
| Usage End Date | object |
| Cost per Quantity ($) | float64 |
| Unrounded Cost ($) | float64 |
| Rounded Cost ($) | int64 |
| Total Cost (INR) | int64 |

## 3. Numeric Fields Stored as Text

No object/string columns contained parseable numeric values in this dataset.

## 4. Missing Values

- Total missing cells: **0**
- Every column has zero missing values.

## 5. Numeric Summary

| Column | Max | Mean | Median | Zero Count |
|---|---:|---:|---:|---:|
| Usage Quantity | 1,699 | 281.14 | 129 | 0 |
| CPU Utilization (%) | 100 | 50.0445 | 50.12 | 11 |
| Memory Utilization (%) | 100 | 50.0098 | 49.93 | 3 |
| Network Inbound Data (Bytes) | 9.99983e+11 | 4.99958e+11 | 4.99724e+11 | 0 |
| Network Outbound Data (Bytes) | 1.00086e+12 | 5.00458e+11 | 5.00194e+11 | 0 |
| Cost per Quantity ($) | 9.9999 | 5.0566 | 5.0542 | 0 |
| Unrounded Cost ($) | 13,990.8 | 1,419.92 | 557.242 | 0 |
| Rounded Cost ($) | 13,991 | 1,419.92 | 557 | 13 |
| Total Cost (INR) | 1.16125e+06 | 117,853 | 46,231 | 13 |

## 6. IQR Outlier Checks

Outliers are values below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR. Counts are per column; a row may be counted in multiple columns.

| Column | Lower Fence | Upper Fence | Outliers |
|---|---:|---:|---:|
| Usage Quantity | -579.424 | 1,110.85 | 70 |
| CPU Utilization (%) | -50.5475 | 150.553 | 0 |
| Memory Utilization (%) | -50.325 | 150.435 | 0 |
| Network Inbound Data (Bytes) | -5.02166e+11 | 1.50114e+12 | 0 |
| Network Outbound Data (Bytes) | -5.01639e+11 | 1.5016e+12 | 0 |
| Cost per Quantity ($) | -4.89683 | 15.0106 | 0 |
| Unrounded Cost ($) | -2,398.29 | 4,504.23 | 11,332 |
| Rounded Cost ($) | -2,399 | 4,505 | 11,323 |
| Total Cost (INR) | -199,117 | 373,915 | 11,323 |

## 7. CPU and Memory Percentage Validation

Missing values are included in the PASS/FAIL validation.

| Column | Minimum | Maximum | Outside 0–100 | Missing | Result |
|---|---:|---:|---:|---:|---|
| CPU Utilization (%) | 0.00 | 100.00 | 0 | 0 | PASS |
| Memory Utilization (%) | 0.00 | 100.00 | 0 | 0 | PASS |

Both columns contain no missing values or out-of-range values.

## 8. Cost Formula Verification

Formula checked independently for each row:

`Usage Quantity × Cost per Quantity ($) = Unrounded Cost ($)`

- Tolerance: **$0.01**
- Rows checked: **124,275**
- Mismatches: **0**
- Maximum absolute difference: **$0.0000000500**
- Result: **PASS**

Mismatch output: `outputs/cost_mismatches.csv` (zero rows; header-only when no mismatches).

`Rounded Cost ($)` is stored as whole dollars. Comparing it to the unrounded product with a one-cent tolerance flags expected rounding differences. Therefore, it is not used as the exact-value comparison field.

In this dataset, 121,748 rows differ from the raw product by more than $0.01 when compared with `Rounded Cost ($)`.

## 9. Rounded Cost ($) versus Unrounded Cost ($)

- Compared all 124,275 rows against nearest-whole-dollar rounding using pandas round-half-to-even semantics.
- Mismatch count: **2**.
- Both mismatches are half-dollar tie cases:
  - $3,613.50 was stored as $3,613, whereas ties-to-even gives $3,614.
  - $3,838.50 was stored as $3,839, whereas ties-to-even gives $3,838.
- These differences may occur because the upstream data producer uses a different rounding convention for exact half-dollar values.
- The upstream rounding convention needs confirmation.
- Original dataset values have not been modified. Both mismatches are documented for review.

## 10. Zero Rounded Cost Investigation

- 13 rows have zero `Rounded Cost ($)` and/or `Total Cost (INR)`; all 13 have both fields equal to zero.
- Their underlying `Unrounded Cost ($)` values range from $0.1382 to $0.4893.
- All are below $0.50 and are consistent with rounding to the nearest whole dollar.
- The INR zeros follow from the rounded USD amount being zero.

## 11. Date Validation

- Both usage date columns were parsed as datetimes.
- Parse failures: **0**.
- Rows where Usage End Date is earlier than Usage Start Date: **0**.
- Validation rule: `Usage End Date >= Usage Start Date`.

## 12. Negative Quantities and Prices

- Negative `Usage Quantity` values: **0**.
- Negative `Cost per Quantity ($)` values: **0**.
- No negative values were observed in either field.

No negative-value correction was necessary for this dataset. If negative quantities or prices occur in future data, they should be investigated against billing and business rules rather than automatically removed or converted to positive values.

## 13. Overall Conclusion

- Dataset contains 124,275 rows and 15 columns.
- No missing values were detected.
- Numeric fields are already represented with numeric data types.
- CPU and memory utilization values fall within the required 0–100 range.
- The unrounded cost formula passes the $0.01 tolerance check.
- Two rounding mismatches were identified and documented for upstream clarification.
- Thirteen zero rounded-cost records were investigated and are consistent with whole-dollar rounding.
- Date validation passed with zero invalid date ranges.
- No negative quantities or prices were observed.
- IQR outliers are present in Usage Quantity, Unrounded Cost ($), Rounded Cost ($), and Total Cost (INR). These are statistical flags for review, not automatically invalid records.

**Final notebook execution status must be updated after successfully running all cells following the latest data-path correction.**