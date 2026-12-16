# Exploratory Data Analysis (EDA) Report

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  
**Dataset:** GCP Cloud Billing Cost (`master_v0.1.csv`)  
**Prepared by:** Member 1  
**Date:** 16 December 2026

---

## 1. Objective

The objective of this Exploratory Data Analysis is to understand cloud billing costs, service-level spending, regional distribution, resource-level costs and utilisation patterns.

The analysis helps identify useful insights and supports the development of the FinOpsFlow Power BI dashboard.

## 2. Dataset Overview

| Description | Result |
|---|---:|
| Total records | 124,275 |
| Total columns | 18 |
| Cloud services | 23 |
| Unique resources | 1,000 |
| Regions | 6 |
| Monthly periods | 24 |
| Missing values | 0 |
| Duplicate records | 0 |

## 3. Overall Cost Analysis

| Metric | Result |
|---|---:|
| Total unrounded cost | $176,460,601.38 |
| Total rounded cost | $176,460,632.00 |
| Average cost per record | $1,419.92 |
| Median cost per record | $557.24 |

The average cost is higher than the median, indicating that some high-cost records influence the overall average.

## 4. Service-Level Cost Analysis

The five highest-cost services identified were:

| Service | Total cost (approx. USD) |
|---|---:|
| Cloud Tasks | $15.72 million |
| Dialogflow | $14.46 million |
| Secret Manager | $14.36 million |
| Cloud Scheduler | $13.42 million |
| Cloud Functions | $13.27 million |

Cloud Tasks recorded the highest total cost among the 23 services.

## 5. Monthly Cost Analysis

The dataset covers 24 months, from January 2022 to December 2023.

- Highest monthly cost: May 2023 – approximately $7.83 million.
- Lowest monthly cost: December 2023 – approximately $5.63 million.

**Important observation:** December 2023 contains 4,237 records, so its lower cost may be related to incomplete data coverage. It should not automatically be interpreted as genuine cost savings.

## 6. Regional Cost Analysis

| Region | Total cost (approx. USD) |
|---|---:|
| us-central1 | $32.18 million |
| us-east1 | $30.93 million |
| asia-east1 | $30.42 million |
| us-west1 | $29.12 million |
| europe-west1 | $28.15 million |
| asia-south1 | $25.66 million |

The us-central1 region recorded the highest total cost, while asia-south1 recorded the lowest.

## 7. Resource-Level Cost Analysis

The resource-level analysis grouped billing records by resource ID and identified the highest-cost resources.

The top resource was `resource_186`, with an associated total cost of approximately $558,972.17.

The top 10 resources were identified and visualised using a horizontal bar chart in the EDA notebook.

## 8. CPU and Memory Utilisation Analysis

CPU and memory utilisation were analysed using descriptive statistics and histograms.

| Metric | CPU | Memory |
|---|---:|---:|
| Average | 50.04% | 50.01% |
| Median | 50.12% | 49.93% |
| Minimum | 0% | 0% |
| Maximum | 100% | 100% |

The histograms show a fairly even distribution of records across the utilisation ranges.

## 9. Low-Utilisation Analysis

Low-utilisation records were identified using the following condition:

- CPU utilisation below 20%.
- Memory utilisation below 20%.

Results:

| Metric | Result |
|---|---:|
| Low-utilisation billing records | 4,943 |
| Associated unrounded cost | $6,947,094.31 |

Cloud Tasks recorded the highest associated cost among these records, followed by Dialogflow and Secret Manager.

Cloud SQL had the highest number of low-utilisation billing records, with 314 records.

**Note:** These figures represent billing records, not unique resources. Associated costs are not confirmed savings. Further investigation is necessary before recommending resource optimisation.

## 10. Visualisations Created

The following charts were created in `notebooks/06_eda.ipynb`:

1. Top 5 services by cost.
2. Monthly cloud cost trend.
3. Regional cost distribution.
4. Top 10 resources by cost.
5. CPU utilisation distribution.
6. Memory utilisation distribution.

## 11. Conclusion

The EDA identified important patterns in cloud spending across services, regions, resources and time periods.

The analysis also highlighted billing records with low CPU and memory utilisation that may require further investigation.

These findings will support the development of the FinOpsFlow Power BI dashboard, particularly the monthly overview, service analysis, regional analysis, resource utilisation and cost optimisation pages.

---

**Prepared by:** Member 1 – FinOpsFlow Project