# FinOpsFlow – SQLite Database Evidence Audit

**Date:** 21 December 2026  
**Database:** `data/finopsflow.db`

## 1. Tables and row counts

| Table | Rows |
|---|---:|
| staging_cloud_billing | 124,275 |
| dim_service | 23 |
| dim_resource | 1,000 |
| dim_month | 24 |
| fact_cloud_billing | 124,275 |
| simulated_business | 1,000 |

## 2. Fact table schema

- Primary key: `usage_id`
- Foreign keys: `service_id`, `resource_key`, `month_key`
- Cost columns: `unrounded_cost`, `rounded_cost`, `total_cost_inr`
- Duration columns: `duration_hours`, `spans_months`
- Total columns: 19

## 3. Cost validation

Expected total: $176,460,601.38  
Actual total: $176,460,601.38  
Difference: $0.00

**Result: PASS**

## 4. Foreign-key validation

Executed `PRAGMA foreign_key_check;`

Result: No foreign-key violations.

**Result: PASS**

## 5. Simulated business validation

- Total records: 1,000
- Unique business IDs: 1,000
- Unique resources: 1,000
- Minimum allocation: 100%
- Maximum allocation: 100%
- SIMULATED-labelled records: 1,000

**Result: PASS**

## 6. Simulated cost reconciliation

Original cost: $176,460,601.38  
Allocated cost: $176,460,601.38  
Difference: $0.00

**Result: PASS**

## 7. Overall status

The SQLite database passed the table-count, fact-table schema inspection, total-cost, foreign-key, simulated-business allocation, labelling and cost-reconciliation checks.

Remaining work: review all SQL analytical queries and cross-check dimension outputs against the agreed schema.
