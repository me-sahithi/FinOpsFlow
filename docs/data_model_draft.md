# FinOpsFlow – Data Model Design

## 1. Project Overview

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Purpose:** To organise cloud billing data for cost analysis, resource utilisation monitoring, and unit economics reporting in Power BI.

The project uses a star-schema approach with one central fact table connected to three dimension tables.

## 2. Data Source

- **Dataset:** GCP Cloud Billing Cost
- **Source:** Hugging Face – `sairamn/gcp-cloud-billing-cost`
- **Raw records:** 124,275
- **Raw columns:** 15
- **Cleaned records:** 124,275
- **Cleaned columns:** 18
- **Time period:** January 2022 – December 2023
- **Data nature:** Synthetic dataset

The dataset is used for demonstrating cloud cost analysis, resource utilisation monitoring, and unit economics reporting.

## 3. Implemented SQLite Data Model

The implemented database follows a star-schema structure consisting of:

- One central fact table: `fact_cloud_billing`
- Three dimension tables: `dim_service`, `dim_resource`, and `dim_month`

The SQLite database also contains staging and simulated business tables.

### 3.1 Fact Table: `fact_cloud_billing`

This table stores the main cloud billing and usage records.

**Implemented columns:**

| Column | Description |
|---|---|
| `usage_id` | Unique billing record identifier and primary key |
| `service_id` | Foreign key referencing `dim_service` |
| `resource_key` | Foreign key referencing `dim_resource` |
| `month_key` | Foreign key referencing `dim_month` |
| `usage_quantity` | Quantity of cloud service usage |
| `usage_unit` | Unit of measurement |
| `region_zone` | Cloud region or zone |
| `cpu_utilization` | CPU utilisation percentage |
| `memory_utilization` | Memory utilisation percentage |
| `network_inbound_bytes` | Incoming network data |
| `network_outbound_bytes` | Outgoing network data |
| `usage_start_date` | Usage start timestamp |
| `usage_end_date` | Usage end timestamp |
| `cost_per_quantity` | Cost per unit of usage |
| `unrounded_cost` | Original unrounded cost |
| `rounded_cost` | Rounded cost |
| `total_cost_inr` | Total cost in INR |
| `duration_hours` | Usage duration in hours |
| `spans_months` | Indicates whether usage spans multiple months |

**Validation results:**

- Total fact records: 124,275
- Unique usage IDs: 124,275
- Duplicate usage IDs: 0
- Foreign-key violations: 0

The fact table preserves all 124,275 billing records.

### 3.2 Dimension Tables

#### A. `dim_service`

Stores the unique cloud services.

| Column | Description |
|---|---|
| `service_id` | Primary key |
| `service_name` | Unique cloud service name |

**Validation results:**
- Total records: 23
- Unique service IDs: 23
- Duplicate service names: 0

**Note:** `usage_unit` is stored in the fact table in the current implementation. It is not currently a column in `dim_service`.

#### B. `dim_resource`

Stores the unique cloud resources.

| Column | Description |
|---|---|
| `resource_key` | Primary key |
| `resource_id` | Unique original resource identifier |

**Validation results:**
- Total records: 1,000
- Unique resource keys: 1,000
- Duplicate resource IDs: 0

**Note:** Service Name and Region are not stored as columns in the current `dim_resource` table. They remain available through the fact table and service dimension relationships.

#### C. `dim_month`

Stores the monthly reporting periods.

| Column | Description |
|---|---|
| `month_key` | Primary key |
| `year` | Calendar year |
| `month_number` | Numeric month |
| `month_name` | Month name |

**Validation results:**
- Total records: 24
- Unique month keys: 24
- Reporting period: January 2022 – December 2023

**Note:** A separate `year_month` column is not currently implemented. The year-month label can be derived from `month_key`.

## 4. Implemented Relationships

The SQLite database uses the following relationships:

| Dimension table | Dimension key | Fact table key | Relationship |
|---|---|---|---|
| `dim_service` | `service_id` | `service_id` | One-to-many |
| `dim_resource` | `resource_key` | `resource_key` | One-to-many |
| `dim_month` | `month_key` | `month_key` | One-to-many |

Each dimension contains unique keys, and each fact record maps to valid dimension records.

**Important:** These relationships have been validated in SQLite. The corresponding Power BI relationships still need to be checked.

## 5. Data Model Considerations

1. The fact table must preserve all 124,275 cleaned billing records.
2. Dimension primary keys must be unique and non-null.
3. Each fact record must map to valid service, resource, and month dimension records.
4. Relationships must not unintentionally duplicate billing records.
5. Monthly reporting follows the agreed usage-start-month allocation rule.
6. Records spanning multiple months are assigned to the month of their Usage Start Date for monthly reporting.
7. December 2023 contains 4,237 records. Its coverage completeness has not been independently confirmed, so monthly trends should be interpreted cautiously.
8. The dataset is synthetic and must be described accordingly.
9. Simulated business information must be clearly labelled as hypothetical.
10. The current implemented SQLite schema should not be changed without team review and approval.

## 6. Validation Requirements and Results

The following database validation checks have been performed:

| Validation | Result | Status |
|---|---:|---|
| Fact table row count | 124,275 | PASS |
| Service dimension row count | 23 | PASS |
| Resource dimension row count | 1,000 | PASS |
| Month dimension row count | 24 | PASS |
| Unique usage IDs | 124,275 | PASS |
| Duplicate usage IDs | 0 | PASS |
| Duplicate dimension keys | 0 | PASS |
| Missing service/resource/month values in staging | 0 | PASS |
| Invalid fact-to-dimension mappings | 0 | PASS |
| Foreign-key violations | 0 | PASS |
| Resource mapped to multiple services | 0 | PASS |
| Resource mapped to multiple regions | 0 | PASS |
| Service mapped to multiple usage units | 0 | PASS |

### Python-to-SQL Reconciliation

The original CSV dataset was independently compared with the SQLite database using a Python validation script.

| Reconciliation check | Result |
|---|---|
| Total record count | Match |
| Total cloud cost | Match |
| Monthly record counts | All 24 months match |
| Monthly costs | Match within negligible floating-point precision differences |
| Service-wise costs | All 23 services match |

**Overall result:** All five reconciliation areas passed.

The reconciliation validates aggregate results; it does not establish complete row-by-row equivalence between the original CSV and every SQLite fact record.

## 7. Status

**Status:** Implemented structure documented – pending team approval and Power BI relationship testing.

The current SQLite schema has been created and validated for row counts, dimension keys, referential integrity, and aggregate reconciliation.

The implemented structure is documented here. Any proposed additions to dimension attributes or changes to the schema require team review and approval.

## 8. Initial Dimension Validation Results

Initial validation was performed using the cleaned master dataset (`master_v0.1.csv`).

| Validation | Result |
|---|---:|
| Fact records | 124,275 |
| Fact columns | 18 |
| Unique resources | 1,000 |
| Unique services | 23 |
| Unique months | 24 |
| Resources mapped to multiple services | 0 |
| Resources mapped to multiple regions | 0 |
| Services mapped to multiple usage units | 0 |
| Duplicate month keys | 0 |
| Missing Resource IDs | 0 |
| Missing Service Names | 0 |
| Missing Usage Months | 0 |

**Validation conclusion:** The initial checks support the creation of the resource, service, and month dimensions. Subsequent SQLite validation confirmed the implemented dimension counts and relationships.

## 9. Outstanding Items

The following activities remain:

1. Obtain final team approval of the implemented database schema.
2. Verify the one-to-many relationships in Power BI.
3. Confirm that Power BI measures and monthly reporting use the agreed usage-start-month allocation rule.
4. Clearly communicate the December 2023 coverage limitation in reports and dashboards.
5. Review whether additional dimension attributes, such as Usage Unit or Year-Month, are needed.
6. Confirm the service classification required for compute-only underutilisation analysis.

## 10. Simulated Business Data

The project includes a `simulated_business` table containing hypothetical business allocation information.

- Total records: 1,000
- Unique business IDs: 1,000
- Unique resources: 1,000
- Allocation percentage: 100% for each record
- Data label: `SIMULATED`

The simulated business table is clearly identified as hypothetical and must not be presented as actual customer or departmental billing information.

---

**Document purpose:** This document records the implemented SQLite data model, its validation results, and the remaining approval and Power BI testing requirements.