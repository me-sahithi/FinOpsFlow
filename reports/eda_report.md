# FinOpsFlow – Exploratory Data Analysis (EDA) Report

## 1. Objective

The objective of this Exploratory Data Analysis (EDA) is to understand cloud billing data, identify cost patterns, analyse service and regional spending, examine resource utilisation, and identify potential areas for cloud cost optimisation.

The analysis focuses on:
- Overall cloud expenditure.
- Service-wise and region-wise cost distribution.
- Monthly cost trends.
- Resource-level spending.
- CPU and memory utilisation.
- Low-utilisation billing records.
- Usage quantity, network usage and duration.
- Monthly record distribution.
- Single-month and multi-month usage patterns.
- Relationships between resource utilisation and cost.

## 2. Dataset Overview

The dataset used for this project is the GCP Cloud Billing Cost dataset obtained from Hugging Face.

**Dataset details:**

| Attribute | Details |
|---|---|
| Dataset name | GCP Cloud Billing Cost |
| Source | Hugging Face |
| Dataset provider | sairamn |
| File name | data.csv |
| Total records | 124,275 |
| Total columns in cleaned master dataset | 18 |
| Time period | January 2022 – December 2023 |
| Number of services | 23 |
| Number of resources | 1,000 |
| Number of regions | 6 |
| Number of months | 24 |

The dataset contains information about cloud services, resource IDs, usage quantities, billing dates, costs, CPU and memory utilisation, network usage and geographical regions.

The dataset appears to be synthetic or simulated. Therefore, findings should be interpreted as analytical results from the available dataset rather than actual customer billing information.

## 3. Overall Cost Analysis

The overall cost analysis was performed to understand the total cloud expenditure recorded in the dataset.

**Key findings:**
- Total billing records analysed: 124,275.
- Total unrounded cost: approximately $176,460,601.38.
- Total rounded cost: approximately $176,460,632.00.

The difference between rounded and unrounded totals is due to rounding at the individual record level.

The analysis provides an overall understanding of cloud expenditure and serves as a baseline for further cost analysis.

## 4. Service-Level Cost Analysis

Service-level analysis was performed to identify which cloud services contribute most to the overall expenditure.

The analysis groups billing records by service name and calculates the total cost for each service.

**Key finding:**

- Cloud Tasks is the highest-cost service, contributing approximately $15.72 million in unrounded cost.

The service-wise cost analysis helps identify services that contribute significantly to total cloud expenditure and may require closer monitoring.

## 5. Monthly Cost Analysis

Monthly cost analysis was performed to understand how cloud expenditure changes over the 24-month period.

The billing records were grouped by usage month, and the total cost was calculated for each month.

**Key findings:**
- Highest-cost month: May 2023, approximately $7.83 million.
- Lowest-cost month: December 2023, approximately $5.63 million.

The monthly trend helps identify changes in expenditure over time and highlights months that may require further investigation.

## 6. Regional Cost Analysis

Regional cost analysis was performed to understand the distribution of cloud expenditure across different geographical regions.

The analysis groups billing records by region and calculates the total cost for each region.

**Key finding:**

- The highest-cost region is us-central1, with approximately $32.18 million in unrounded cost.

This analysis helps compare regional expenditure and identify geographical areas that contribute significantly to overall cloud spending.

## 7. Resource-Level Cost Analysis

Resource-level cost analysis was conducted to identify individual resources with high billing costs.

The analysis groups records by resource ID and calculates the total cost for each resource.

**Key finding:**

- The highest-cost resource is resource_186, with approximately $558,972.17 in unrounded cost.

Resource-level analysis helps identify resources that contribute significantly to cloud expenditure and may need further investigation.

## 8. CPU and Memory Utilisation Analysis

CPU and memory utilisation were analysed to understand the utilisation patterns of cloud resources.

**CPU utilisation statistics:**

| Metric | Value |
|---|---:|
| Mean | 50.04% |
| Median | 50.12% |
| Minimum | 0% |
| Maximum | 100% |

**Memory utilisation statistics:**

| Metric | Value |
|---|---:|
| Mean | 50.01% |
| Median | 49.93% |
| Minimum | 0% |
| Maximum | 100% |

The results show that CPU and memory utilisation values are distributed across the full range from 0% to 100%.

These measurements help understand resource usage patterns and support further utilisation analysis.

## 9. Low-Utilisation Analysis

Low-utilisation analysis was performed to identify billing records where both CPU and memory utilisation were below 20%.

**Condition used:**
- CPU Utilization (%) < 20
- Memory Utilization (%) < 20

### 9.1 Overall Low-Utilisation Findings

**Key findings:**
- Low-utilisation billing records: 4,943.
- Associated unrounded cost: approximately $6,947,094.31.
- Distinct resources represented: 979.
- Cloud Tasks has the highest associated low-utilisation cost, at approximately $669,611.56.
- Cloud SQL has the highest number of low-utilisation billing records, with 314 records.

### 9.2 Hours-Based Low-Utilisation Analysis

A separate analysis was performed using only billing records with the usage unit set to Hours. This provides a narrower view of potential compute-resource optimisation candidates.

**Additional condition:**
- Usage Unit = Hours.

**Key findings:**
- Hours-based low-utilisation records: 1,380.
- Associated unrounded cost: approximately $979,242.60.
- Distinct resources represented: 270.
- Six services were included in this analysis.

| Service | Billing Records | Associated Cost (USD) |
|---|---:|---:|
| Cloud SQL | 314 | 220,122.45 |
| Cloud Spanner | 256 | 193,454.75 |
| App Engine | 187 | 144,291.68 |
| Compute Engine | 202 | 143,137.19 |
| Cloud Dataproc | 178 | 140,618.73 |
| Cloud Dataflow | 243 | 137,617.81 |
| **Total** | **1,380** | **979,242.60** |

**Important note:** These figures represent associated billing costs, not confirmed savings. The results identify records and resources that may require further investigation before any cost optimisation or savings estimates are made. CPU and memory utilisation may not be meaningful indicators for every service type, so the hours-based analysis provides a more focused comparison.


## 10. Visualisations Created

The following visualisations were created during the EDA process:

1. Top 5 services by total cost.
2. Monthly cloud cost trend.
3. Regional cost distribution.
4. Top 10 resources by total cost.
5. CPU utilisation distribution.
6. Memory utilisation distribution.
7. Usage quantity by service – Requests.
8. Usage quantity by service – Hours.
9. Usage quantity by service – GB.
10. Total network inbound usage by service.
11. Total network outbound usage by service.
12. Usage duration distribution.
13. Monthly billing record count.
14. Single-month versus multi-month billing records.
15. Resource utilisation versus cost correlation heatmap.

These visualisations help communicate the findings and make patterns in cloud billing data easier to understand.

## 11. Conclusion

The EDA provided an overview of cloud expenditure, service-wise costs, regional spending, resource-level costs and utilisation patterns.

The analysis identified high-cost services and resources, monthly cost variations, low-utilisation billing records and differences in usage quantities across services.

The results can support further investigation into cloud cost optimisation and resource monitoring.

However, potential savings should be validated through additional analysis before being treated as actual savings.

## 12. Usage Quantity Analysis by Service

Usage quantity was analysed by grouping records according to service name and usage unit.

The analysis considered three usage units: Requests, Hours and GB.

**Key findings:**

- Cloud Tasks recorded the highest usage among services measured in Requests, with approximately 3.09 million requests.
- Cloud SQL recorded the highest usage among services measured in Hours, with approximately 1.01 million hours.
- Artifact Registry recorded the highest usage among services measured in GB, with approximately 350,573 GB.

Separate visualisations were created for Requests, Hours and GB to make comparisons within each usage unit.

**Observation:**

Usage quantities measured in different units cannot be directly compared. Therefore, the analysis compares services within the same usage unit.

## 13. Network Inbound and Outbound Usage Analysis

Network usage was analysed to understand the amount of inbound and outbound data transferred by different cloud services.

The analysis calculated total and average inbound and outbound network data for each service.

**Key findings:**

- Cloud SQL recorded the highest total inbound network usage, approximately 3.76 × 10¹⁵ bytes.
- Cloud SQL also recorded the highest total outbound network usage, approximately 3.76 × 10¹⁵ bytes.
- Cloud Build recorded the lowest total inbound and outbound network usage.
- Average inbound and outbound network usage values were relatively close.

Separate visualisations were created for total inbound and outbound network usage by service.

**Observation:**

Network usage analysis helps identify services with high data-transfer activity and supports further investigation of network-related cloud costs.

## 14. Usage Duration Analysis

Usage duration was analysed using the derived `duration_hours` column.

The analysis was performed to understand how long billing records represent resource usage.

**Key statistics:**

| Metric | Value |
|---|---:|
| Total records | 124,275 |
| Mean duration | 138.29 hours |
| Standard deviation | 154.23 hours |
| Minimum duration | 1 hour |
| 25th percentile | 37 hours |
| Median duration | 89 hours |
| 75th percentile | 184 hours |
| Maximum duration | 2,179 hours |

A histogram was created to examine the distribution of usage durations.

**Observation:**

The distribution is right-skewed, meaning most records have comparatively shorter durations while a smaller number of records have much longer durations.

Long-duration records are not automatically data errors and should be interpreted in the context of the billing period.

## 15. Monthly Billing Record Count Analysis

Monthly billing record counts were calculated by grouping records according to `usage_month`.

The analysis helps understand how the number of billing records varies across the 24-month period.

**Key findings:**
- Total billing records: 124,275.
- Number of months analysed: 24.
- Highest record count: August 2022, with 5,412 records.
- Lowest record count: December 2023, with 4,237 records.

A bar chart was created to compare the number of billing records across months.

**Observation:**

Monthly record counts vary over the analysis period. December 2023 has the lowest record count, which may require further investigation. A lower count alone does not establish missing or incomplete data.

### December 2023 Billing Record Investigation

A daily billing-record investigation was performed to understand why December 2023 had the lowest monthly record count.

**Key findings:**
- Total December 2023 records: 4,237.
- Daily record counts were generally higher during the first part of the month.
- A decline was observed during the final week.
- December 30 had only 17 records.
- No records had a usage start date on December 31.
- The latest usage end date was December 31, 2023.
- Only 12 records had a usage end date on December 31.

**Conclusion:**

The investigation identified a substantial decline in billing-record start dates during the final week of December 2023.

The average daily record count from January 2022 to November 2023 was approximately 171.7 records. In comparison, daily records declined from 133 on December 24 to just 17 on December 30, with no records starting on December 31.

The average usage duration also declined towards the end of December, from 66.8 hours on December 24 to 10.1 hours on December 30, compared with an overall average of 138.3 hours.

These findings strongly suggest that the dataset ends around December 31, 2023, and that December 2023 has incomplete coverage.

**Important implication:** December 2023's lower billing-record count and cost should not be interpreted as a normal monthly trend or evidence of cost savings. Monthly costs are allocated using the usage start month, so this boundary effect should be considered when interpreting monthly comparisons.

## 16. Single-Month and Multi-Month Usage Analysis

Billing records were classified according to whether their usage periods span more than one calendar month.

The `spans_months` column was used for this analysis.

**Key findings:**

| Usage category | Number of records | Percentage |
|---|---:|---:|
| Single-month records | 101,683 | 81.82% |
| Multi-month records | 22,592 | 18.18% |
| Total | 124,275 | 100% |

A bar chart was created to compare single-month and multi-month billing records.

**Observation:**

Most billing records fall within a single calendar month, while approximately 18.18% span multiple months.

Multi-month records require careful consideration when allocating costs to individual months, as the full record cost should not automatically be assigned to only one month.

## 17. Resource Utilisation vs Cost Analysis

The relationship between CPU utilisation, memory utilisation and unrounded cloud cost was analysed using correlation.

**Correlation results:**

| Comparison | Correlation |
|---|---:|
| CPU Utilisation vs Cost | 0.000704 |
| Memory Utilisation vs Cost | -0.001862 |
| CPU Utilisation vs Memory Utilisation | -0.002265 |

**Key findings:**

- CPU utilisation has almost no linear correlation with cloud cost.
- Memory utilisation also has almost no linear correlation with cloud cost.
- CPU and memory utilisation have almost no linear correlation with each other.

A correlation heatmap was generated to visualise these relationships.

**Note:** Correlation does not imply causation. These results describe linear relationships across the dataset and do not establish that utilisation has no effect on cost in every service or resource.

## 18. Limitations and Considerations

The following limitations should be considered when interpreting the analysis:

1. **Synthetic dataset:** The dataset is synthetic and may not fully represent actual cloud billing patterns or real-world business conditions.

2. **Usage-based cost allocation:** Monthly cost analysis uses the usage start month. Records spanning multiple calendar months may therefore affect monthly cost interpretation.

3. **Multi-month billing records:** Approximately 18.18% of records span multiple calendar months. Their costs should be interpreted carefully when performing monthly comparisons.

4. **Incomplete December 2023 coverage:** The sharp decline in daily billing records toward the end of December 2023 suggests that the dataset may end around December 31, 2023. December's lower cost should not be interpreted as a normal monthly trend or confirmed savings.

5. **Low-utilisation does not mean confirmed savings:** Billing costs associated with low-utilisation records are potential investigation candidates, not guaranteed savings.

6. **Utilisation and cost relationship:** The correlation analysis shows very weak linear relationships between CPU utilisation, memory utilisation and cost. This does not establish that utilisation has no effect on cloud costs.

7. **Simulated business assumptions:** Any business metrics, unit economics or savings scenarios introduced later should be clearly labelled as illustrative or hypothetical.