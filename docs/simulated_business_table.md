# FinOpsFlow – Simulated Business Table Design

## 1. Purpose

The simulated business table will provide illustrative business context for the cloud billing dataset.

The original dataset does not contain actual customer, department, business-unit, or revenue information. Therefore, this table will contain hypothetical values created only for project demonstration.

## 2. Proposed Table Name

`simulated_business`

## 3. Proposed Columns

| Column Name | Description |
|---|---|
| business_id | Unique identifier for each simulated business unit |
| department | Hypothetical department name |
| business_unit | Hypothetical business unit |
| environment | Development, Testing, or Production |
| owner_team | Hypothetical team responsible for the resource |
| cost_center | Simulated cost-centre identifier |
| allocation_percentage | Illustrative percentage of cloud cost allocated |

## 4. Data Generation Rules

1. All business information will be generated artificially.
2. No real customer or employee information will be used.
3. Each business record will have a unique business ID.
4. Each simulated business assignment must be linked to a valid resource ID when resource-level allocation is implemented.
5. Allocation percentages must be documented and controlled.
6. If a resource's cost is divided among multiple business units, its allocation percentages must total 100%.
7. A fixed random seed will be used if random values are generated, ensuring reproducibility.
8. The generated table and all related reports must be labelled `SIMULATED`.

## 5. Cost Allocation Logic

Illustrative allocated cost will be calculated using:

**Allocated Cost = Original Billing Cost × Allocation Percentage / 100**

The allocated amounts represent a distribution of existing billing costs. They must not be treated as additional cloud expenditure.

Where multiple business units share a resource, the total allocation percentage for that resource must equal 100%.

## 6. Important Limitations

- These values do not represent actual company departments or business units.
- Allocated costs are illustrative, not actual departmental spending.
- The simulated table must not be presented as original billing data.
- Simulated ownership does not establish actual resource ownership.
- No actual revenue or profit margin can be calculated without additional real business information.

## 7. Intended Use

The table may be used to demonstrate:

- Illustrative cost allocation by department.
- Cost-centre comparisons.
- Business-unit cost analysis.
- Environment-based cost reporting.
- Power BI filtering and reporting.

## 8. Validation Requirements

Before implementation approval, verify:

- Business IDs are unique and non-null.
- Resource references match valid resource IDs.
- Allocation percentages are within the range 0–100%.
- Allocation percentages total 100% for each fully allocated resource.
- Allocated costs reconcile with the original billing costs.
- Random generation is reproducible using the documented seed.

## 9. Status

**Status:** Design draft – pending team review and implementation.

The final columns, resource mapping, allocation rules, and generated records will be confirmed before creating the simulated dataset.