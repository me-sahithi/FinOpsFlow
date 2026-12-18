# FinOpsFlow – Data Model Design

## 1. Project Overview

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Purpose:** To organise cloud billing data for cost analysis, resource utilisation monitoring, and unit economics reporting in Power BI.

## 2. Data Source

- **Dataset:** GCP Cloud Billing Cost
- **Source:** Hugging Face – `sairamn/gcp-cloud-billing-cost`
- **Raw records:** 124,275
- **Raw columns:** 15
- **Cleaned records:** 124,275
- **Cleaned columns:** 18
- **Time period:** January 2022 – December 2023
- **Data nature:** Synthetic dataset.

## 3. Proposed Data Model

The proposed model follows a star-schema approach, with one central fact table connected to three dimension tables.

### 3.1 Fact Table: fact_cloud_billing

This table stores the main billing and usage records.

**Key fields:**
- Resource ID
- Service ID (foreign key)
- Month Key (foreign key)
- Service Name
- Region
- Usage Start Date
- Usage End Date
- Usage Quantity
- Usage Unit
- Unrounded Cost
- Rounded Cost
- CPU Utilization (%)
- Memory Utilization (%)
- Network Inbound Data (Bytes)
- Network Outbound Data (Bytes)
- Duration Hours
- Usage Month
- Spans Months

The fact table should preserve the original cleaned billing record count.

### 3.2 Dimension Tables

**dim_service**

- Service ID (primary key)
- Service Name
- Usage Unit

**dim_resource**

- Resource ID (primary key)
- Service Name
- Region

**dim_month**

- Month Key (primary key)
- Year
- Month Number
- Month Name
- Year-Month

## 4. Relationships

The proposed relationships are:

- `dim_service[Service ID]` → `fact_cloud_billing[Service ID]`
- `dim_resource[Resource ID]` → `fact_cloud_billing[Resource ID]`
- `dim_month[Month Key]` → `fact_cloud_billing[Month Key]`

Each dimension should have a unique primary key. Relationships should follow a one-to-many structure, with the dimension on the one side and the fact table on the many side.

## 5. Data Model Considerations

1. The fact table should retain all 124,275 cleaned records.
2. Dimension primary keys must be unique and non-null.
3. Each fact record should map to the correct dimension records.
4. Relationships must not unintentionally duplicate billing records.
5. Monthly reporting will use the agreed usage-start-month allocation rule.
6. Records spanning multiple months will be assigned to the month of their Usage Start Date for monthly reporting.
7. December 2023 has potentially incomplete coverage and must be clearly identified in monthly reporting.
8. The dataset is synthetic and should be described accordingly.
9. Simulated business information, if introduced, must be clearly labelled as hypothetical.

## 6. Validation Requirements

Before final approval, verify:

- Fact table row count.
- Dimension table row counts.
- Uniqueness of dimension primary keys.
- No null dimension keys.
- Referential integrity between fact and dimension tables.
- Correct one-to-many relationships.
- Correct monthly allocation.

## 7. Status

**Status:** Draft – pending team review and technical validation.

The final structure will be confirmed after reviewing the dimension tables, SQL schema, and Power BI relationships.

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

**Validation conclusion:** The initial checks support the proposed resource, service, and month dimension structures.

**Pending validation:** Dimension table creation, primary-key uniqueness, foreign-key integrity, SQL schema validation, and Power BI relationship testing.

**Coverage note:** December 2023 contains 4,237 records and may have incomplete coverage. This must be considered when interpreting monthly trends.