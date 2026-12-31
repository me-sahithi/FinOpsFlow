# FinOpsFlow – Reconciliation Reference

## 1. Dataset Information

- Source: GCP Cloud Billing Cost Dataset
- File: `data.csv`
- Original records: 124,275
- Original columns: 15
- Time coverage: January 2022 – December 2023
- Unique services: 23
- Unique resources: 1,000
- Unique regions/zones: 6

## 2. Verified Date Coverage

- First usage start: 2022-01-01 00:00:00
- Last usage start: 2023-12-30 19:00:00
- First usage end: 2022-01-01 11:00:00
- Last usage end: 2023-12-31 00:00:00
- Unique months: 24
- December 2023 records: 4,237

## 3. Date Cleaning Results

- Records processed: 124,275
- Missing usage dates: 0
- Invalid dates: 0
- Negative durations: 0
- Zero durations: 0
- Records spanning multiple months: 22,592

## 4. Master Dataset v0.1

- Output file: `data/master_v0.1.csv`
- Records: 124,275
- Columns: 18
- Missing values: 0

### Additional Columns Created

- `duration_hours`
- `usage_month`
- `spans_months`

## 5. Data Quality Checks

- Duplicate rows: 0
- Negative numeric values: 0
- CPU utilization outside 0–100%: 0
- Memory utilization outside 0–100%: 0

## 6. Cost Reference

- Total Unrounded Cost (USD): $176,460,601.38
- Total Rounded Cost (USD): $176,460,632

The difference is due to row-level rounding.

## 7. Pending Reconciliation

**Last reviewed:** 31 December 2026

- M2 canonical numeric validation: In progress
- M3 dimension verification: In progress
- SQL and Python reconciliation: Fresh SQLite rebuild and core totals verified; final integrated dataset reconciliation and peer review remain pending
- Peer review: Pending

## 8. Notes

These figures are verified reference checkpoints from the selected public dataset. The dataset is synthetic/public and is being used because original company billing data is unavailable.

Member 1's Notebook 07 provides a secondary numeric validation cross-check. It does not replace Member 2's canonical validation deliverable.

The fresh SQLite rebuild verified 124,275 staging records and 124,275 fact records, with total unrounded cost of $176,460,601.38.

All final figures must be recalculated and reconciled against the final integrated dataset before final reporting.