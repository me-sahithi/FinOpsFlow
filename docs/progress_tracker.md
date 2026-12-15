# FinOpsFlow – Project Progress Tracker

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  
**Dataset:** GCP Cloud Billing Cost (`data.csv`)  
**Last Updated:** 15 December 2026  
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
| Progress tracker update | In progress |
| Git commit and push of latest work | Pending |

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

- Review and finalise the EDA notebook.
- Update and verify project documentation.
- Commit and push the latest changes to `me-sahithi`.
- Continue integration with other team members' work.
- Complete remaining project deliverables and dashboard preparation.

## 5. GitHub Workflow

- Member 1 branch: `me-sahithi`
- Changes should be committed to the assigned member branch.
- Do not push directly to `main`.
- Update the existing Pull Request when new work is pushed.

---

**Status:** Member 1's date cleaning, master data cleaning, and initial EDA work have been completed. Documentation finalisation and GitHub updates remain.