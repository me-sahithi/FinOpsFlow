# FinOpsFlow – Project Charter

**Project Title:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  
**Project Type:** Data Analytics Internship Project  
**Project Period:** 12 December 2026 – 4 January 2027  
**Team Leader:** Member 1  
**Document Status:** Draft for Team Review  
**Version:** 1.0

---

## 1. Project Background

Cloud platforms generate large volumes of billing and resource-utilisation data. Analysing this data helps organisations understand cloud spending, identify cost patterns, monitor resource usage, and discover potential cost-optimisation opportunities.

FinOpsFlow aims to develop a cloud cost intelligence solution using a cloud billing dataset. The project will combine data cleaning, validation, exploratory analysis, SQL-based data management, and Power BI visualisation to create an analytical dashboard.

## 2. Project Objectives

The main objectives are to:

- Analyse cloud spending across services, regions, resources, and time periods.
- Identify cost trends and unusual billing records.
- Examine CPU and memory utilisation to identify potential under-utilised resources.
- Develop a structured data model for analytical reporting.
- Use SQL to query and validate cloud billing information.
- Build a Power BI dashboard to communicate key findings.
- Create an illustrative unit economics and cost-allocation model using simulated business data.

## 3. Project Scope

### In Scope

- Raw dataset inspection and documentation.
- Data cleaning and transformation using Python.
- Data-quality and numeric validation.
- Exploratory Data Analysis (EDA).
- Creation of fact and dimension tables.
- SQL database development and analytical queries.
- Cloud cost and resource-utilisation analysis.
- Simulated business data for illustrative cost allocation.
- Power BI dashboard development.
- Project documentation and final reporting.

### Out of Scope

- Accessing actual confidential cloud billing accounts.
- Making changes to live cloud infrastructure.
- Implementing automated cloud cost optimisation.
- Claiming simulated business allocations as actual organisational financial data.
- Treating potential savings estimates as guaranteed savings.

## 4. Dataset Description

**Dataset Source:** Hugging Face – `sairamn/gcp-cloud-billing-cost`  
**Original File:** `data.csv`  
**Dataset Type:** Synthetic cloud billing dataset.

Expected dataset characteristics:

| Attribute | Details |
|---|---|
| Records | 124,275 |
| Original columns | 15 |
| Cloud services | 23 |
| Resources | 1,000 |
| Regions | 6 |
| Time period | January 2022 – December 2023 |
| Monthly coverage | 24 months |

The dataset includes billing costs, service names, resource identifiers, usage dates, usage quantities, utilisation metrics, network usage, and regional information.

The dataset is synthetic and does not represent actual customer billing records.

## 5. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Data cleaning, validation and analysis |
| Pandas | Data manipulation |
| Jupyter Notebook | Executing and documenting analysis |
| SQL / SQLite | Data storage, querying and validation |
| Power BI | Dashboard development |
| Git and GitHub | Version control and team collaboration |
| Markdown | Project documentation |

## 6. Proposed Data Model

The project will use a structured analytical model consisting of:

- **Fact Table:** `fact_cloud_billing`
- **Dimension Table:** `dim_service`
- **Dimension Table:** `dim_resource`
- **Dimension Table:** `dim_month`

The fact table will contain billing and usage records, with relationships to the relevant dimensions.

The proposed model and relationships will be validated before final implementation.

## 7. Team Structure and Responsibilities

All team members are expected to contribute to the project and participate in reviews, testing, documentation, and integration.

| Team Member | Responsibility |
|---|---|
| Member 1 – Team Leader | Coordination, data cleaning, EDA, documentation and integration oversight |
| Member 2 | Dimension cleaning, data modelling and related validation |
| Member 3 | Data-quality, anomaly and utilisation analysis |
| Member 4 | Numeric validation, SQL and related analytical tasks |

Responsibilities may be adjusted through team discussion to maintain balanced contributions.

The team leader will coordinate progress, review submissions, track deliverables, and support integration.

## 8. Project Timeline

| Period | Planned Activities |
|---|---|
| 12–17 December 2026 | Dataset inspection, cleaning, validation and initial EDA |
| 18–22 December 2026 | Documentation, dimension modelling, SQL preparation and integration |
| 23 December 2026 | Project preview and progress review |
| 24–29 December 2026 | Dashboard development, additional analysis and testing |
| 30 December 2026 – 4 January 2027 | Final integration, documentation, report completion and submission |

The schedule may be updated based on team progress and mentor feedback.

## 9. Key Deliverables

1. Raw dataset and data dictionary.
2. Cleaned master dataset.
3. Data-cleaning and validation notebooks.
4. Exploratory Data Analysis notebook and report.
5. Fact and dimension tables.
6. SQL database and analytical queries.
7. Simulated business allocation dataset and documentation.
8. Power BI dashboard.
9. Project Charter and technical documentation.
10. Final project report and presentation.

## 10. Assumptions and Constraints

- The selected dataset is suitable for demonstrating cloud cost analytics.
- The dataset is synthetic and does not contain actual customer or departmental information.
- Simulated business information will be clearly labelled as illustrative.
- The team will use GitHub branches for individual contributions.
- Project progress depends on timely completion and review of team deliverables.
- The available dataset may have coverage limitations that must be documented.

## 11. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Data-quality issues | Perform validation and document exceptions |
| Inconsistent team submissions | Use agreed naming conventions and review checklists |
| GitHub merge conflicts | Use separate branches and controlled pull requests |
| Incorrect analytical results | Reconcile Python, SQL and dashboard outputs |
| Incomplete dataset coverage | Document limitations and avoid misleading conclusions |
| Delays in deliverables | Track progress and communicate pending tasks early |

## 12. Success Criteria

The project will be considered successful when:

- The cleaned dataset passes agreed validation checks.
- Fact and dimension tables are created and their relationships are validated.
- SQL queries produce consistent results.
- Analytical findings are reproducible.
- The Power BI dashboard presents meaningful cloud cost insights.
- Simulated allocations are clearly distinguished from actual billing data.
- Project documentation and final reports are complete.
- Team contributions are integrated and reviewed.

## 13. Approval and Review

This Project Charter is a working document and will be reviewed by the team and mentor.

Any significant changes to project scope, deliverables, or timelines should be documented and agreed upon by the team.

**Prepared by:** Team Leader, FinOpsFlow  
**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine