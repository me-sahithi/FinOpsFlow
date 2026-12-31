# FinOpsFlow – Simulated Business Table

**Last reviewed:** 31 December 2026
## 1. Purpose

The simulated business table provides illustrative business context for the cloud billing dataset.

The original dataset does not contain actual customer, department, business-unit, or revenue information. Therefore, this table contains hypothetical values generated exclusively for project demonstration.

## 2. Implemented Table

**Table name:** `simulated_business`

**Storage locations:**
- CSV: `outputs/simulated_business.csv`
- SQLite: `data/finopsflow.db`
- SQL creation script: `sql/04_simulated_business.sql`
- Python generation script: `scripts/generate_simulated_business.py`

## 3. Implemented Columns

| Column Name | Description |
|---|---|
| business_id | Unique identifier for each simulated business assignment |
| resource_id | Resource linked to the simulated business assignment |
| department | Hypothetical department name |
| business_unit | Hypothetical business unit |
| environment | Development, Testing, or Production |
| owner_team | Hypothetical responsible team |
| cost_center | Simulated cost-centre identifier |
| allocation_percentage | Illustrative percentage of cloud cost allocated |
| data_label | Identifies records as SIMULATED |

## 4. Data Generation Rules

1. All business information is artificially generated.
2. No real customer or employee information is used.
3. Each business record has a unique business ID.
4. Each simulated assignment is linked to a valid resource ID.
5. Each resource currently has one simulated business assignment.
6. Each resource has an allocation percentage of 100%.
7. A fixed random seed of 42 is used to support reproducibility.
8. All generated records are labelled `SIMULATED`.

## 5. Cost Allocation Logic

Illustrative allocated cost is calculated using:

**Allocated Cost = Original Billing Cost × Allocation Percentage / 100**

The current implementation assigns 100% of each resource's cost to its single simulated business assignment.

The allocated amounts represent a distribution of existing billing costs. They must not be treated as additional cloud expenditure.

### Cost Reconciliation Results

| Metric | Amount |
|---|---:|
| Original billing cost | $176,460,601.38 |
| Allocated cost | $176,460,601.38 |
| Difference | $0.00 |

**Result:** Overall cost reconciliation passed. The allocated cost matches the original billing cost after rounding to two decimal places.

**Rounding note:** Independently rounded department totals add up to $176,460,601.39, which is $0.01 higher than the overall billing total. This is a department-level rounding difference.

## 6. Important Limitations

- These values do not represent actual company departments or business units.
- Allocated costs are illustrative, not actual departmental spending.
- Simulated data must not be presented as original billing data.
- Simulated ownership does not establish actual resource ownership.
- No actual revenue or profit margin can be calculated without additional real business information.
- Multiple-business-unit allocation per resource is not currently implemented.

## 7. Intended Use

The table may be used to demonstrate:

- Illustrative cost allocation by department.
- Cost-centre comparisons.
- Business-unit cost analysis.
- Environment-based cost reporting.
- Power BI filtering and reporting.

## 8. Validation Results

| Validation | Result |
|---|---:|
| Total generated records | 1,000 |
| Unique business IDs | 1,000 |
| Unique resource IDs | 1,000 |
| Duplicate resource IDs | 0 |
| Missing values | 0 |
| Invalid allocation percentages | 0 |
| Minimum allocation | 100% |
| Maximum allocation | 100% |
| Invalid resource references | 0 |
| Non-simulated records | 0 |
| SQLite imported records | 1,000 |

The CSV generation, SQLite table creation, data import, resource mapping, and allocation-range checks completed successfully.

### Reproducibility Details

- Random seed: 42.
- Resources are read in sorted order before generation.
- A fixed random seed is used to support reproducible output.
- Byte-for-byte comparison of the original and regenerated CSV files: Not independently verified in this review.

## 9. Status

**Status: Implemented – generation, SQLite integration, validation, and overall cost reconciliation completed.**

The implementation contains 1,000 simulated business assignments, with one assignment per resource and 100% allocation.

Overall allocated costs match original billing costs after rounding to two decimal places. The fixed random seed and sorted resource order support reproducible generation; however, byte-for-byte reproducibility has not been independently verified in this review.
