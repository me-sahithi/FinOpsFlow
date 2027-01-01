# FinOpsFlow - Final SQL Validation and Reconciliation Report

## 1. Project Overview

This report documents the final numeric validation, SQLite database
validation, independent Python-SQL verification, and monthly and
service-level reconciliation performed for the FinOpsFlow project.

The objective was to verify data quality, database consistency,
financial calculations, and reconciliation accuracy.

## 2. Dataset Overview

- Total records: 124,275
- Total columns: 15
- Source: gcp_numeric_validation/data/data.csv
- Database: SQLite
- Database table: cloud_billing

## 3. Numeric Data Validation

The numeric validation notebook was executed after the latest
data-path correction.

- Missing values: 0
- Invalid date ranges: 0
- Negative quantities or prices: 0
- CPU utilization out-of-range records: 0
- Memory utilization out-of-range records: 0
- Rounded cost mismatches: 2
- Zero rounded-cost records investigated: 13

The unrounded cost formula passed the $0.01 tolerance check.

The two rounding mismatches were documented for upstream clarification.
The 13 zero rounded-cost records were consistent with whole-dollar
rounding.

IQR outliers were identified in Usage Quantity, Unrounded Cost ($),
Rounded Cost ($), and Total Cost (INR). These are statistical flags
and were not automatically classified as invalid records.

## 4. SQLite Database Validation

The SQLite database contains a table named cloud_billing.

The implemented data types include:

- TEXT for resource identifiers, service names, units, regions and dates.
- REAL for usage quantities, utilization and unrounded financial values.
- INTEGER for network byte counts, rounded costs and INR totals.

The database loader validates the expected record count and unrounded
cost total.

Expected records: 124,275
Expected unrounded cost: $176,460,601.38

The loader raises an error and exits with a non-zero status if
either validation fails.

Database validation completed successfully.

## 5. Independent Python-SQL Reconciliation

Python calculations were independently compared against SQLite totals.

| Metric | Python | SQLite | Result |
|---|---:|---:|---|
| Total Rows | 124,275 | 124,275 | PASS |
| Unrounded Cost ($) | 176,460,601.38 | 176,460,601.38 | PASS |
| Rounded Cost ($) | 176,460,632 | 176,460,632 | PASS |
| Total Cost (INR) | 14,646,232,456 | 14,646,232,456 | PASS |

All four independent reconciliation checks passed.

Verification script:
gcp_numeric_validation/sql/03_verify_python_sql.py

## 6. Monthly and Service-Level Reconciliation

Monthly and service-level totals were independently compared.

Service groups compared: 23
Record count differences: 0
Unrounded cost differences: 0
Rounded cost differences: 0
INR total differences: 0

Final result: PASS

All monthly and service-level comparisons matched.

Generated files:
- outputs/monthly_reconciliation.csv
- outputs/service_reconciliation.csv

## 7. Notebook Execution Status

The numeric validation notebook was executed after the latest
data-path correction.

All notebook cells finished executing without reported errors,
and the notebook was saved with its execution results.

Notebook:
gcp_numeric_validation/02_numeric_checks.ipynb

## 8. Dashboard Deliverable

The Power BI dashboard page titled Data Quality and Trust
was developed as part of the FinOpsFlow project.

The dashboard includes:
- Data quality KPI cards
- Monthly cloud billing cost trend
- Cloud spending by service
- Data quality status visualization

Dashboard file:
dashboard/FinOpsFlow_Page7_Working.pbix

## 9. Documentation and Verification Files

The project documentation includes:

- reports/numeric_validation_report.md
- reports/sql_notes.md
- reports/python_sql_reconciliation.md
- reports/monthly_service_reconciliation.md
- reports/final_reconciliation_report.md

## 10. Final Conclusion

The numeric validation, SQLite database checks, independent
Python-SQL reconciliation, and monthly and service-level
reconciliation were completed.

All four independent Python-SQL financial and record-count checks
passed. Monthly and service-level comparisons showed zero differences.

Two rounding mismatches remain documented for upstream clarification.
They are not hidden or treated as resolved.

The final notebook execution completed successfully following
the latest data-path correction.

Overall status: VALIDATION AND RECONCILIATION COMPLETED.
