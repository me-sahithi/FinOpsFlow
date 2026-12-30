
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "data.csv"
DB_FILE = PROJECT_DIR / "cloud_billing.db"
OUTPUT_DIR = PROJECT_DIR / "outputs"
REPORT_DIR = PROJECT_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Check required files
if not DATA_FILE.exists():
    sys.exit(f"ERROR: Dataset not found: {DATA_FILE}")

if not DB_FILE.exists():
    sys.exit(f"ERROR: Database not found: {DB_FILE}")

# Load CSV data
df = pd.read_csv(DATA_FILE)

df["Usage Start Date"] = pd.to_datetime(df["Usage Start Date"])
df["Billing Month"] = df["Usage Start Date"].dt.to_period("M").astype(str)

metrics = [
    "Total_Records",
    "Unrounded_Cost",
    "Rounded_Cost",
    "Total_INR"
]

# Python monthly aggregation
monthly_python = df.groupby("Billing Month").agg(
    Total_Records=("Resource ID", "count"),
    Unrounded_Cost=("Unrounded Cost ($)", "sum"),
    Rounded_Cost=("Rounded Cost ($)", "sum"),
    Total_INR=("Total Cost (INR)", "sum")
).reset_index()

# Python service aggregation
service_python = df.groupby("Service Name").agg(
    Total_Records=("Resource ID", "count"),
    Unrounded_Cost=("Unrounded Cost ($)", "sum"),
    Rounded_Cost=("Rounded Cost ($)", "sum"),
    Total_INR=("Total Cost (INR)", "sum")
).reset_index()

# SQL aggregation
conn = sqlite3.connect(DB_FILE)

monthly_sql = pd.read_sql_query("""
SELECT
    SUBSTR("Usage Start Date", 1, 7) AS Billing_Month,
    COUNT(*) AS Total_Records,
    SUM("Unrounded Cost ($)") AS Unrounded_Cost,
    SUM("Rounded Cost ($)") AS Rounded_Cost,
    SUM("Total Cost (INR)") AS Total_INR
FROM cloud_billing
GROUP BY SUBSTR("Usage Start Date", 1, 7)
ORDER BY Billing_Month
""", conn)

service_sql = pd.read_sql_query("""
SELECT
    "Service Name" AS Service_Name,
    COUNT(*) AS Total_Records,
    SUM("Unrounded Cost ($)") AS Unrounded_Cost,
    SUM("Rounded Cost ($)") AS Rounded_Cost,
    SUM("Total Cost (INR)") AS Total_INR
FROM cloud_billing
GROUP BY "Service Name"
ORDER BY "Service Name"
""", conn)

conn.close()

# Compare monthly results
monthly_comparison = monthly_python.merge(
    monthly_sql,
    left_on="Billing Month",
    right_on="Billing_Month",
    suffixes=("_Python", "_SQL"),
    validate="one_to_one"
)

# Compare service results
service_comparison = service_python.merge(
    service_sql,
    left_on="Service Name",
    right_on="Service_Name",
    suffixes=("_Python", "_SQL"),
    validate="one_to_one"
)

def check_comparison(data, label):
    results = {}

    for metric in metrics:
        python_col = f"{metric}_Python"
        sql_col = f"{metric}_SQL"

        if metric == "Unrounded_Cost":
            differences = ~np.isclose(
                data[python_col],
                data[sql_col],
                rtol=0,
                atol=0.01
            )
        else:
            differences = data[python_col] != data[sql_col]

        results[metric] = int(differences.sum())

    print(f"\n{label} reconciliation:")
    print(f"Groups compared: {len(data)}")

    for metric, count in results.items():
        print(f"{metric} differences: {count}")

    return results

monthly_results = check_comparison(
    monthly_comparison, "Monthly"
)

service_results = check_comparison(
    service_comparison, "Service"
)

# Save comparison CSVs
monthly_comparison.to_csv(
    OUTPUT_DIR / "monthly_reconciliation.csv",
    index=False
)

service_comparison.to_csv(
    OUTPUT_DIR / "service_reconciliation.csv",
    index=False
)

# Count records crossing calendar months
cross_month_records = int(
    (df["Usage Start Date"].dt.to_period("M") !=
     pd.to_datetime(df["Usage End Date"]).dt.to_period("M")).sum()
)

all_results = list(monthly_results.values()) + list(
    service_results.values()
)

overall_pass = all(value == 0 for value in all_results)

# Generate report
report = f"""# Monthly and Service-Level Reconciliation

## Objective

Compare monthly and service-level billing totals independently
calculated using Python and SQLite.

## Methodology

- Python calculations were performed directly from the CSV dataset.
- SQL calculations were performed using the cloud_billing SQLite table.
- Records were grouped by Usage Start Date month for monthly analysis.
- Each record was assigned entirely to its Usage Start Date month.
- No proportional cost allocation was performed for records crossing
  calendar months.
- Unrounded costs were compared with a tolerance of $0.01.

## Dataset Summary

- Total CSV records: {len(df):,}
- Unique billing months: {len(monthly_python)}
- Unique services: {len(service_python)}
- Records crossing calendar months: {cross_month_records:,}

## Monthly Reconciliation

- Groups compared: {len(monthly_comparison)}
- Record count differences: {monthly_results["Total_Records"]}
- Unrounded cost differences: {monthly_results["Unrounded_Cost"]}
- Rounded cost differences: {monthly_results["Rounded_Cost"]}
- INR total differences: {monthly_results["Total_INR"]}

## Service-Level Reconciliation

- Groups compared: {len(service_comparison)}
- Record count differences: {service_results["Total_Records"]}
- Unrounded cost differences: {service_results["Unrounded_Cost"]}
- Rounded cost differences: {service_results["Rounded_Cost"]}
- INR total differences: {service_results["Total_INR"]}

## Final Result

{"PASS - All monthly and service-level comparisons matched." if overall_pass else "FAIL - One or more reconciliation differences were found."}

## Generated Files

- outputs/monthly_reconciliation.csv
- outputs/service_reconciliation.csv
"""

report_file = REPORT_DIR / "monthly_service_reconciliation.md"
report_file.write_text(report, encoding="utf-8")

print("\nReport saved:", report_file)
print("Comparison CSV files saved in:", OUTPUT_DIR)

if overall_pass:
    print("\nFINAL RESULT: ALL RECONCILIATION CHECKS PASSED")
else:
    print("\nFINAL RESULT: RECONCILIATION FAILED")
    sys.exit(1)
