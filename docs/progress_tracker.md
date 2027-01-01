# FinOpsFlow – Project Progress Tracker

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  
**Dataset:** GCP Cloud Billing Cost (`data.csv`)  
**Last Updated:** 31 December 2026

**Project Branch:** `me-sahithi`

## 1. Project Setup

| Task | Status |
|---|---|
| GitHub repository created | Completed |
| Team branches created | Completed |
| Raw dataset added and verified | Completed |
| Project folder structure created | Completed |
| `.gitignore` configured | Completed |
| README and requirements files created | Completed |

## 2. Member 1 – Data Cleaning and Analysis

| Task | Status |
|---|---|
| Raw dataset inspection | Completed |
| Date cleaning | Completed |
| Date validation | Completed |
| Master data cleaning | Completed |
| Missing-value and duplicate checks | Completed |
| Numeric range and date checks | Completed |
| Master dataset generated (`master_v0.1.csv`) | Completed |
| Exploratory Data Analysis notebook (`06_eda.ipynb`) | Completed |
| Service cost analysis | Completed |
| Monthly cost trend analysis | Completed |
| Regional cost analysis | Completed |
| Resource cost analysis | Completed |
| CPU utilisation distribution | Completed |
| Memory utilisation distribution | Completed |
| Low-utilisation analysis by service | Completed |
| EDA findings and interpretations documented | Completed |
| EDA report (`eda_report.md`) | Completed |
| EDA documentation review | Completed |
| Numeric validation secondary cross-check (`07_numeric_validation.ipynb`) | Completed |
| Fresh execution of notebooks 05, 06 and 07 | Completed |
| Progress tracker update | Completed |
| Git commit and push of latest work | Completed |

## 3. EDA Key Findings

- Total unrounded cost: **$176,460,601.38**
- Total services analysed: **23**
- Total resources analysed: **1,000**
- Total regions analysed: **6**
- Total monthly periods analysed: **24**
- Highest-cost service: **Cloud Tasks**
- Highest-cost region: **us-central1**
- Records with both CPU and memory utilisation below 20%: **4,943**
- Associated cost of those records: **$6,947,094.31**

**Note:** Associated low-utilisation costs are not guaranteed savings. Further investigation is required.

## 4. Pending Work

| Task | Responsible Member(s) | Status |
|---|---|---|
| Numeric data validation and cost checks | Member 2 | In progress |
| Dimension cleaning and validation | Member 3 | In progress |
| Data quality, anomaly and low-utilisation validation | Member 4 | In progress |
| Complete and review all members' deliverables | All members | Pending |
| Review and merge members' Pull Requests | Team Leader | Pending |
| Integrate cleaned datasets into the final project dataset | Team | Pending |
| Complete SQLite database and SQL queries | Team | Pending |
| Complete simulated business and unit economics table | Team | Pending |
| Build all 7 Power BI dashboard pages | Team | In progress (3 of 7 pages implemented) |
| Complete Project Charter and project documentation | Team | In progress |
| Prepare final project report | Team | Pending |
| Conduct peer review and final validation | All members | Pending |
| Prepare preview presentation and mentor update | Team Leader / Team | Pending |
| Final project integration and submission | All members | Pending |

## 5. GitHub Workflow

- Member 1 branch: `me-sahithi`
- Changes should be committed to the assigned member branch.
- Do not push directly to `main`.
- Update the existing Pull Request when new work is pushed.

---

**Status:** Member 1's date cleaning, master data cleaning, EDA, secondary numeric validation cross-check and latest notebook checks have been completed. The secondary cross-check does not replace Member 2's canonical numeric validation, which remains in progress. The Team Leader has implemented the first three Power BI pages (Executive Overview, Resource Utilization and Cost Analysis), created the initial report relationships, tested key visual interactions and documented the dashboard. Four dashboard pages, final dashboard QA, team integration, peer review and final submission tasks remain pending.
