# FinOpsFlow: Cloud Cost Intelligence & Unit Economics Engine

## 1. Project Overview

FinOpsFlow is a cloud cost intelligence and unit economics project designed to analyse cloud billing data, understand spending patterns, identify underutilised resources, and explore potential cloud cost optimisation opportunities.

The project aims to develop an interactive Power BI dashboard supported by Python-based data processing, SQL analysis, and data quality validation.

## 2. Dataset Information

**Dataset:** GCP Cloud Billing Cost Dataset  
**Source:** [Hugging Face – GCP Cloud Billing Cost Dataset](https://huggingface.co/datasets/sairamn/gcp-cloud-billing-cost)

The project uses a publicly available dataset for analysis and development.

**Data transparency:** The selected dataset is synthetic/public data and is not original company billing data. It is being used because original company billing data is unavailable for this internship project.

The raw dataset and generated CSV files are stored locally and excluded from this public repository.

## 3. Project Tools and Technologies

- Python – Data cleaning, validation, and analysis
- SQL – Data querying and reconciliation
- Power BI – Interactive dashboard development
- Excel – Data inspection and validation
- Git and GitHub – Version control and team collaboration

## 4. Repository Structure

FinOpsFlow/
├── data/             # Local datasets (not tracked)
├── docs/             # Project documentation
├── notebooks/        # Python Jupyter notebooks
├── reports/          # Data cleaning and analysis reports
├── sql/              # Database schema and SQL queries
├── scripts/          # Supporting scripts
├── outputs/          # Generated outputs
├── powerbi/          # Power BI dashboard files
├── src/              # Reusable source code
├── requirements.txt  # Python dependencies
└── README.md         # Project overview and instructions

## 5. Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/me-sahithi/FinOpsFlow.git
   ```

2. Navigate to the project directory:

   ```bash
   cd FinOpsFlow
   ```

3. Install the required Python packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Download the dataset from the source linked above and place the raw CSV file at:

   `data/data.csv`

5. Open the notebooks folder in Jupyter or VS Code to run the analysis notebooks.

## 6. Git Collaboration Workflow

The team uses separate branches to manage individual contributions.

- Each team member works on their assigned branch.
- The `main` branch is reserved for integrated and reviewed work.
- Team members should commit and push changes to their own branches.
- Changes are submitted through Pull Requests.
- Pull Requests should be reviewed before merging into `main`.
- Avoid committing raw datasets, generated CSV files, or unnecessary temporary files.

## 7. Project Status

**Last updated:** 31 December 2026

Completed work includes:
- Raw dataset inspection, date cleaning, and master dataset preparation.
- Exploratory data analysis and documented findings.
- Secondary numeric validation cross-check.
- SQLite database rebuild and verification of core record counts and cost totals.
- Simulated business table generation, validation, and cost allocation reconciliation.
- Project documentation and GitHub branch-based workflow.

Remaining work includes:
- Member 2's canonical numeric validation and Member 3's dimension verification.
- Final integration and reconciliation of all team deliverables.
- Completion and review of the Power BI dashboard.
- Peer review, final project report, presentation, and submission.

**Important:** The simulated business table contains hypothetical business assignments. It does not represent actual customers, departments, revenue, or profit. The secondary numeric validation cross-check does not replace Member 2's canonical validation deliverable.

---

**FinOpsFlow – Turning Cloud Billing Data into Cost Intelligence.**