# Monthly and Service-Level Reconciliation

## Objective

Compare monthly and service-level billing totals independently
calculated using Python and SQLite.

## Methodology

- Python calculations were performed directly from the CSV dataset.
- SQL calculations were performed using the cloud_billing SQLite table.
- Records were grouped by Usage Start Date month for monthly analysis.
- Each record was assigned entirely to its Usage Start Date month.
- No proportional cost allocation was performed for records crossing
  calendar months.
- Unrounded costs were compared with a tolerance of $0.01.

## Dataset Summary

- Total CSV records: 124,275
- Unique billing months: 24
- Unique services: 23
- Records crossing calendar months: 22,592

## Monthly Reconciliation

- Groups compared: 24
- Record count differences: 0
- Unrounded cost differences: 0
- Rounded cost differences: 0
- INR total differences: 0

## Service-Level Reconciliation

- Groups compared: 23
- Record count differences: 0
- Unrounded cost differences: 0
- Rounded cost differences: 0
- INR total differences: 0

## Final Result

PASS - All monthly and service-level comparisons matched.

## Generated Files

- outputs/monthly_reconciliation.csv
- outputs/service_reconciliation.csv
