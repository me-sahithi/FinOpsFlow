# GCP Cloud Billing Numeric Validation

1. Keep the source file at `data/data.csv`.
2. Install: `pip install pandas numpy jupyter ipykernel`.
3. Open `02_numeric_checks.ipynb` in Jupyter or VS Code and choose a Python 3 kernel.
4. Run all cells. The notebook writes `outputs/cost_mismatches.csv`.
5. Read `reports/numeric_validation_report.md` and `reports/sql_notes.md`.

The notebook included here was executed successfully against the supplied CSV.
## Project Validation Summary

### Dataset Information
- Dataset: GCP Cloud Billing Cost
- Source: Hugging Face
- Total Records: 124,275
- Total Columns: 15

### Validation Performed
- Data type and missing value checks
- Numeric statistical analysis
- Zero-value identification
- IQR-based outlier detection
- CPU and Memory utilization range validation (0–100%)
- Billing cost formula verification with $0.01 tolerance
- Rounded cost validation
- Date sequence validation
- Negative quantity and unit price checks

### Key Findings
- No missing values were identified.
- No CPU or Memory range violations were found.
- No invalid date sequences were found.
- No negative usage quantities or unit prices were found.
- Two rounded-cost mismatches were identified and investigated.
- Thirteen zero-cost records were investigated and found consistent with whole-dollar rounding.

### Tools and Technologies
Python, Pandas, Jupyter Notebook, SQL, VS Code, Git and GitHub.

### How to Run
### How to Run

1. Clone or download the project repository.
2. Install the required Python libraries:

   ```bash
   pip install pandas numpy
   ```

3. Open `gcp_numeric_validation/02_numeric_checks.ipynb` in Jupyter Notebook or VS Code.
4. Select the Python kernel.
5. Run all notebook cells to execute the numeric validations.

### SQL Database Loading

1. Ensure the dataset is available at `gcp_numeric_validation/data/data.csv`.
2. Run the SQL loader from the repository root:

   ```bash
   python gcp_numeric_validation/sql/02_load.py
   ```

3. The script creates and loads the SQLite database and validates the expected row count and total cost. It raises an error if validation fails.

### Generated Output Files

The numeric validation generates these four CSV files in the `gcp_numeric_validation/outputs/` folder:

- `cost_mismatches.csv`
- `date_validation_issues.csv`
- `rounded_cost_mismatches.csv`
- `zero_cost_investigation.csv`

Validation reports are available in the `gcp_numeric_validation/reports/` folder.

