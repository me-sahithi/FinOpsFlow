
from pathlib import Path
import sqlite3
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "data.csv"
DB_PATH = PROJECT_ROOT / "data" / "finopsflow.db"

print("Loading original CSV...")
csv_df = pd.read_csv(CSV_PATH)

print("Connecting to SQLite database...")

with sqlite3.connect(DB_PATH) as connection:
    sql_count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM fact_cloud_billing",
        connection
    ).iloc[0, 0]

    sql_cost = pd.read_sql_query(
        "SELECT SUM(unrounded_cost) AS total FROM fact_cloud_billing",
        connection
    ).iloc[0, 0]

    sql_monthly_count = pd.read_sql_query(
        """
        SELECT month_key, COUNT(*) AS sql_records
        FROM fact_cloud_billing
        GROUP BY month_key
        """,
        connection
    )

    sql_monthly_cost = pd.read_sql_query(
        """
        SELECT month_key, SUM(unrounded_cost) AS sql_cost
        FROM fact_cloud_billing
        GROUP BY month_key
        """,
        connection
    )

    sql_service_cost = pd.read_sql_query(
        """
        SELECT ds.service_name, SUM(f.unrounded_cost) AS sql_cost
        FROM fact_cloud_billing f
        JOIN dim_service ds ON f.service_id = ds.service_id
        GROUP BY ds.service_name
        """,
        connection
    )

csv_df["Usage Start Date"] = pd.to_datetime(csv_df["Usage Start Date"])
csv_df["month_key"] = csv_df["Usage Start Date"].dt.strftime("%Y-%m")

csv_monthly_count = (
    csv_df.groupby("month_key").size()
    .rename("csv_records").reset_index()
)

csv_monthly_cost = (
    csv_df.groupby("month_key")["Unrounded Cost ($)"].sum()
    .rename("csv_cost").reset_index()
)

csv_service_cost = (
    csv_df.groupby("Service Name")["Unrounded Cost ($)"].sum()
    .rename("csv_cost").reset_index()
)

monthly_counts = csv_monthly_count.merge(
    sql_monthly_count, on="month_key", how="outer"
)

monthly_costs = csv_monthly_cost.merge(
    sql_monthly_cost, on="month_key", how="outer"
)

service_costs = csv_service_cost.merge(
    sql_service_cost,
    left_on="Service Name",
    right_on="service_name",
    how="outer"
)
csv_count = len(csv_df)
checks = {
    "Total record count": csv_count == sql_count,
    "Total cost rounded to cents": round(
        csv_df["Unrounded Cost ($)"].sum(), 2
    ) == round(sql_cost, 2),
    "Monthly record counts": (
        monthly_counts["csv_records"].eq(
            monthly_counts["sql_records"]
        )
    ).all(),
    "Monthly costs": (
        (monthly_costs["csv_cost"] - monthly_costs["sql_cost"])
        .abs().fillna(float("inf")) < 0.005
    ).all(),
    "Service-wise costs": (
        (service_costs["csv_cost"] - service_costs["sql_cost"])
        .abs().fillna(float("inf")) < 0.005
    ).all(),
}

print("\n========== RECONCILIATION RESULTS ==========")
print(f"CSV records: {len(csv_df):,}")
print(f"SQLite records: {sql_count:,}")
print(f"CSV cost: ${csv_df['Unrounded Cost ($)'].sum():,.2f}")
print(f"SQLite cost: ${sql_cost:,.2f}")

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

if not all(checks.values()):
    failed = [name for name, passed in checks.items() if not passed]
    raise AssertionError(
        "Reconciliation failed: " + ", ".join(failed)
    )

print("\nAll reconciliation checks passed!")
