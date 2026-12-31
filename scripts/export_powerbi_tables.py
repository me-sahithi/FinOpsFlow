import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "finopsflow.db"
OUTPUT_DIR = BASE_DIR / "data" / "powerbi_import"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

tables = [
    "fact_cloud_billing",
    "dim_service",
    "dim_resource",
    "dim_month",
    "simulated_business"
]

conn = sqlite3.connect(DB_PATH)

for table in tables:
    rows = conn.execute(f'SELECT * FROM "{table}"')
    columns = [description[0] for description in rows.description]

    output_path = OUTPUT_DIR / f"{table}.csv"

    with open(output_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows.fetchall())

    print(f"Exported: {table}")

conn.close()
print("Power BI export completed.")
