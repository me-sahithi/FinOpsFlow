# GCP Cloud Billing Numeric Validation

## Project Overview

This project performs numeric validation and analysis of GCP Cloud Billing data using Python, Pandas, NumPy, Jupyter Notebook, and SQLite.

## Dataset Information

- **Dataset:** GCP Cloud Billing Cost
- **Source:** Hugging Face
- **Total Records:** 124,275
- **Total Columns:** 15
- **Dataset Location:** `gcp_numeric_validation/data/data.csv`

Keep the source CSV file at the specified location.

## Installation

Run the following command from the repository root:

```bash
pip install pandas numpy jupyter ipykernel
```

## How to Run Numeric Validation

1. Open the project repository in VS Code or a terminal.
2. Ensure the dataset exists at `gcp_numeric_validation/data/data.csv`.
3. Open `gcp_numeric_validation/02_numeric_checks.ipynb` in Jupyter Notebook or VS Code.
4. Select a Python 3 kernel.
5. Run all notebook cells.

The notebook generates the validation output files in `gcp_numeric_validation/outputs/`.

## Validation Performed

- Data type and missing value checks
- Numeric statistical analysis
- Zero-value identification
- IQR-based outlier detection
- CPU and Memory utilization range validation (0–100%)
- Billing cost formula verification with $0.01 tolerance
- Rounded cost validation
- Date sequence validation
- Negative quantity and unit price checks

## Key Findings

- No missing values were identified.
- No CPU or Memory range violations were found.
- No invalid date sequences were found.
- No negative usage quantities or unit prices were found.
- Two rounded-cost mismatches were identified and investigated.
- Thirteen zero-cost records were investigated and found consistent with whole-dollar rounding.

## SQLite Database Loading

Run the SQL loader from the repository root:

```bash
python gcp_numeric_validation/sql/02_load.py
```

The script:

- Reads the source CSV dataset.
- Creates and loads the SQLite database.
- Validates the expected row count of 124,275.
- Validates the expected total unrounded cost of $176,460,601.38.
- Raises an error and exits unsuccessfully if either validation fails.

The SQLite database is generated locally at `gcp_numeric_validation/cloud_billing.db` and should not be committed to GitHub.

## Generated Output Files

The numeric validation generates four CSV files in `gcp_numeric_validation/outputs/`:

1. `cost_mismatches.csv`
2. `date_validation_issues.csv`
3. `rounded_cost_mismatches.csv`
4. `zero_cost_investigation.csv`

## Validation Reports

The detailed reports are available in `gcp_numeric_validation/reports/`:

- `numeric_validation_report.md`
- `sql_notes.md`

## Tools and Technologies

Python, Pandas, NumPy, Jupyter Notebook, SQLite, VS Code, Git, and GitHub.
## Running the SQLite Database Loader

Run the following command from the repository root:

```bash
python gcp_numeric_validation/sql/02_load.py
```

The loader reads the billing CSV dataset, creates the SQLite table using the defined schema, and inserts the records into the database.

After loading, it validates:

- Total number of records against the expected count of 124,275.
- Total unrounded cost against the expected value of $176,460,601.38.

The loader reports PASS when both validations succeed. If either validation fails, it raises an error and exits with a non-zero status code.