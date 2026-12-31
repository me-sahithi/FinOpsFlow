
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "data.csv"
DB_FILE = PROJECT_DIR / "cloud_billing.db"


df = pd.read_csv(DATA_FILE)

python_results = {
    "Total Rows": len(df),
    "Unrounded Cost ($)": round(df["Unrounded Cost ($)"].sum(), 2),
    "Rounded Cost ($)": df["Rounded Cost ($)"].sum(),
    "Total Cost (INR)": df["Total Cost (INR)"].sum()
}


conn = sqlite3.connect(DB_FILE)

sql_result = conn.execute("""
    SELECT
        COUNT(*),
        SUM("Unrounded Cost ($)"),
        SUM("Rounded Cost ($)"),
        SUM("Total Cost (INR)")
    FROM cloud_billing
""").fetchone()

conn.close()

sql_results = {
    "Total Rows": sql_result[0],
    "Unrounded Cost ($)": round(sql_result[1], 2),
    "Rounded Cost ($)": sql_result[2],
    "Total Cost (INR)": sql_result[3]
}

# Compare Python and SQL results
print("\nPYTHON VS SQLITE VERIFICATION")
print("-" * 55)

all_passed = True

for metric in python_results:
    python_value = python_results[metric]
    sql_value = sql_results[metric]

    passed = python_value == sql_value

    if not passed:
        all_passed = False

    print(f"\n{metric}")
    print(f"Python : {python_value}")
    print(f"SQLite : {sql_value}")
    print(f"Status : {'PASS' if passed else 'FAIL'}")

print("\n" + "-" * 55)
print("FINAL RESULT:", "ALL CHECKS PASSED" if all_passed else "VERIFICATION FAILED")

if not all_passed:
    raise SystemExit(1)
