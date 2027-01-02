# FinOpsFlow Power BI Dashboard

## 1. Purpose

This document records the Power BI dashboard implementation for FinOpsFlow.
The dashboard demonstrates cloud cost intelligence and resource utilisation analysis.
It uses the project's public cloud billing dataset and illustrative business allocation data.
It is intended for analytical demonstration, not as a representation of actual company billing.

## 2. Data Sources

The dashboard imports CSV exports from the project's data/powerbi_import directory.

The imported tables are:
- fact_cloud_billing.csv
- dim_resource.csv
- dim_service.csv
- dim_month.csv
- simulated_business.csv

The CSV exports are generated from the project's validated SQLite database.
The source data is public and synthetic.
The simulated business allocation is illustrative.

## 3. Data Model and Relationships

The fact_cloud_billing table is the central billing fact table.
The dim_resource table provides resource-level information.
The dim_service table provides service-level information.
The dim_month table supports monthly reporting.
The simulated_business table provides illustrative business allocation information.

The following Power BI relationships were created:
- fact_cloud_billing[resource_key] to dim_resource[resource_key]
- fact_cloud_billing[service_id] to dim_service[service_id]
- simulated_business[resource_id] to dim_resource[resource_id]

These relationships support resource, service and business allocation analysis.
Visual interactions were tested on the report pages.

## 4. Measures

A Total Cost measure was created in Power BI.
The measure aggregates the cloud billing cost.
The displayed overall total was checked against the project baseline.
The expected unrounded total is approximately USD 176,460,601.38.

Measures and visual totals should be interpreted according to the active report filters.
The dashboard uses the imported billing data for its cost calculations.

## 5. Dashboard Pages

### Page 1: Executive Overview

The Executive Overview page provides a summary of cloud spending.
It contains KPI cards for high-level cost information.
It includes a monthly cost trend.
It includes cost analysis by service and region.
Slicers allow users to filter the report.
This page is intended to provide a high-level view of cloud spending.

### Page 2: Resource Utilization

The Resource Utilization page focuses on resource usage.
It includes average CPU utilisation.
It includes average memory utilisation.
It includes a Top 10 costly resources visual.
The visuals support investigation of resource utilisation and cost.
Chart interactions were tested by selecting a service.

### Page 3: Cost Analysis

The Cost Analysis page provides additional cost breakdowns.
It includes a monthly cost chart.
It includes a donut chart showing cost by service.
Selecting a service in the donut chart filters the monthly cost visual.
This interaction was tested during dashboard development.

## 6. Report Interactions

Report slicers support filtering of dashboard data.
Selecting a service in a visual can affect related visuals.
The resource utilisation charts were tested for cross-filtering.
The service cost donut chart was tested against the monthly cost chart.
The displayed results depend on the selected filters.

## 7. Validation and Limitations

The overall cost displayed in Power BI was compared with the project baseline.
The source dataset covers January 2022 through December 2023.
The dataset contains public and synthetic billing records.
The simulated business allocation is illustrative.
Any potential savings or business recommendations are estimates.
They should not be interpreted as guaranteed financial savings.

## 8. Implementation Status

The Power BI CSV imports have been completed.
The main fact and dimension relationships have been created.

Three dashboard pages have been implemented:
- Executive Overview
- Resource Utilization
- Cost Analysis

KPI cards and cost visuals have been added.
Monthly cost trends and service-level cost breakdowns have been implemented.
CPU and memory utilisation visuals have been added.
Top 10 costly resources are displayed.
Report slicers and visual interactions have been tested.
Cross-filtering between relevant visuals has been verified.
The dashboard has been saved as FinOpsFlow_Dashboard.pbix.

Additional dashboard pages and final project integration remain part of the wider team implementation.

## 9. Dashboard File

The Power BI report is stored in the repository as:
FinOpsFlow_Dashboard.pbix

This document describes the dashboard implementation and its current status.
