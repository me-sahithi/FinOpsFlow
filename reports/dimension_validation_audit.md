# FinOpsFlow – Dimension Validation Audit

**Date:** 21 December 2026  
**Database:** `data/finopsflow.db`

## 1. Dimension Table Counts

| Dimension | Actual Records | Expected Records | Status |
|---|---:|---:|---|
| dim_service | 23 | 23 | PASS |
| dim_resource | 1,000 | 1,000 | PASS |
| dim_month | 24 | 24 | PASS |

## 2. Primary Key Validation

| Dimension | Duplicate Keys | Status |
|---|---:|---|
| dim_service | 0 | PASS |
| dim_resource | 0 | PASS |
| dim_month | 0 | PASS |

## 3. Data Consistency Validation

| Validation | Result | Status |
|---|---:|---|
| Resources mapped to multiple services, regions or usage units | 0 | PASS |
| Services mapped to multiple usage units | 0 | PASS |
| Missing service names in staging | 0 | PASS |
| Missing resource IDs in staging | 0 | PASS |
| Missing usage months in staging | 0 | PASS |

## 4. Month Dimension Validation

- Total months: 24
- First month: 2022-01
- Last month: 2023-12
- Missing staging-to-dimension month mappings: 0

December 2023:
- Records: 4,237
- First usage start: 2023-12-01 00:00:00
- Last usage start: 2023-12-30 19:00:00
- Last usage end: 2023-12-31 00:00:00

**Coverage note:** December 2023 requires source-level confirmation before it can be definitively classified as a partial month.

## 5. Fact Table Validation

| Validation | Result | Status |
|---|---:|---|
| Total fact records | 124,275 | PASS |
| Unique usage IDs | 124,275 | PASS |
| Duplicate usage IDs | 0 | PASS |
| Duplicate billing-attribute groups | 0 | PASS |

## 6. Fact-to-Dimension Relationship Validation

| Relationship | Invalid Mappings | Status |
|---|---:|---|
| Fact to Service | 0 | PASS |
| Fact to Resource | 0 | PASS |
| Fact to Month | 0 | PASS |

## 7. Schema Review

The implemented SQLite dimensions currently contain:

- dim_service: service_id, service_name
- dim_resource: resource_key, resource_id
- dim_month: month_key, year, month_number, month_name

The implemented schema differs from the original proposed data model.

The schema difference requires team review and approval before the database is considered fully compliant with the project data contract.

## 8. Overall Conclusion

The implemented SQLite dimensions and fact table passed the recorded row-count, uniqueness, consistency, mapping and duplicate checks.

**Status:** Core integrity validation passed. Final schema approval remains pending.

**Remaining work:**
1. Resolve differences between the proposed and implemented dimension schemas.
2. Confirm the December 2023 coverage classification.
3. Review SQL analytical queries.
4. Validate Power BI relationships against the approved schema.
