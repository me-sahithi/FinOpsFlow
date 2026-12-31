# FinOpsFlow – SQL Analytical Query Audit

**Date:** 21 December 2026  
**Database:** `data/finopsflow.db`  
**SQL script:** `sql/03_analysis_queries.sql`

## 1. Execution Summary

All 10 analytical SQL queries executed successfully without SQL errors.

## 2. Key Validation Results

| Check | Actual Result | Status |
|---|---:|---|
| Total cloud cost | $176,460,601.38 | PASS |
| Total billing records | 124,275 | PASS |
| Services represented | 23 | PASS |
| Regions represented | 6 | PASS |
| Months represented | 24 | PASS |
| December 2023 records | 4,237 | PASS |

The total cloud cost and record count match the previously verified database results.

## 3. Main Analytical Findings

- Highest-cost service: Cloud Tasks – $15,717,480.33.
- Highest-cost region: us-central1 – $32,175,787.73.
- Highest-cost resource: resource_186 – $558,972.17.
- Average CPU utilization: 50.04%.
- Average memory utilization: 50.01%.
- Records with CPU utilization below 20%: 24,897.
- Associated cost for those records: $35,308,691.23.

## 4. Query Review

| Query | Purpose | Review |
|---|---|---|
| 1 | Total cloud cost | Executed successfully |
| 2 | Cost by service | Executed successfully |
| 3 | Cost by region | Executed successfully |
| 4 | Monthly cloud cost | Executed successfully |
| 5 | Top 10 expensive resources | Executed successfully |
| 6 | Low CPU utilization | Requires scope clarification |
| 7 | Average CPU and memory | Record-level average |
| 8 | Cost by service and region | Executed successfully |
| 9 | Overall record count | Executed successfully |
| 10 | Monthly record count | Executed successfully |

## 5. Important Findings and Limitations

### Low CPU utilization

Query 6 uses `cpu_utilization < 20` across the entire fact table.

This includes all services and does not isolate compute-type resources. Therefore, its result must not be treated as the project's compute-only underutilization metric.

The current service dimension does not contain a compute-category field. The project team must resolve the approved schema and classification before producing a compute-only result.

### Average utilization

Query 7 calculates averages across billing records. It is not a unique-resource average.

### December 2023

The December monthly cost is $5,633,568.82, with 4,237 records. This is an observed result, not proof that the month is incomplete.

## 6. Overall Conclusion

All 10 analytical SQL queries executed successfully. The total cloud cost and billing record count match previous database validation results.

**Status:** SQL execution passed. Analytical interpretation and the compute-only underutilization requirement need further review.

**Remaining actions:**
1. Resolve the service classification and dimension schema.
2. Build and validate a compute-only low-utilization query.
3. Review record-level versus resource-level utilization metrics.
4. Complete independent Python-to-SQL reconciliation.
