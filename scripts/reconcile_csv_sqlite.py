
import sqlite3
import pandas as pd

# Project file paths
CSV_PATH = "data/data.csv"
DB_PATH = "data/finopsflow.db"

print("Loading original CSV...")
csv_df = pd.read_csv(CSV_PATH)

print("Connecting to SQLite database...")
connection = sqlite3.connect(DB_PATH)

# 1. Total record count
csv_count = len(csv_df)

sql_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM fact_cloud_billing",
    connection
).iloc[0, 0]

# 2. Total cloud cost
csv_cost = csv_df["Unrounded Cost ($)"].sum()

sql_cost = pd.read_sql_query(
    "SELECT SUM(unrounded_cost) AS total FROM fact_cloud_billing",
    connection
).iloc[0, 0]

# 3. Monthly record counts
csv_df["Usage Start Date"] = pd.to_datetime(
    csv_df["Usage Start Date"]
)
csv_df["month_key"] = (
    csv_df["Usage Start Date"].dt.strftime("%Y-%m")
)

csv_monthly_count = (
    csv_df.groupby("month_key")
    .size()
    .reset_index(name="csv_records")
)

sql_monthly_count = pd.read_sql_query(
    """
    SELECT month_key, COUNT(*) AS sql_records
    FROM fact_cloud_billing
    GROUP BY month_key
    ORDER BY month_key
    """,
    connection
)

monthly_counts = csv_monthly_count.merge(
    sql_monthly_count,
    on="month_key",
    how="outer"
)

# 4. Monthly costs
csv_monthly_cost = (
    csv_df.groupby("month_key")["Unrounded Cost ($)"]
    .sum()
    .reset_index(name="csv_cost")
)

sql_monthly_cost = pd.read_sql_query(
    """
    SELECT month_key, SUM(unrounded_cost) AS sql_cost
    FROM fact_cloud_billing
    GROUP BY month_key
    ORDER BY month_key
    """,
    connection
)

monthly_costs = csv_monthly_cost.merge(
    sql_monthly_cost,
    on="month_key",
    how="outer"
)

# 5. Service-wise costs
csv_service_cost = (
    csv_df.groupby("Service Name")["Unrounded Cost ($)"]
    .sum()
    .reset_index(name="csv_cost")
)

sql_service_cost = pd.read_sql_query(
    """
    SELECT ds.service_name,
           SUM(f.unrounded_cost) AS sql_cost
    FROM fact_cloud_billing f
    JOIN dim_service ds
        ON f.service_id = ds.service_id
    GROUP BY ds.service_name
    """,
    connection
)

service_costs = csv_service_cost.merge(
    sql_service_cost,
    left_on="Service Name",
    right_on="service_name",
    how="outer"
)

# Display results
print("\n========== RECONCILIATION RESULTS ==========")

print("\n1. Total record count")
print("CSV:", csv_count)
print("SQLite:", sql_count)
print("Match:", csv_count == sql_count)

print("\n2. Total cloud cost")
print("CSV:", round(csv_cost, 2))
print("SQLite:", round(sql_cost, 2))
print("Difference:", round(csv_cost - sql_cost, 2))

print("\n3. Monthly record counts")
print(monthly_counts.to_string(index=False))

print("\nMonthly count differences:")
print(
    monthly_counts["csv_records"].fillna(0).eq(
        monthly_counts["sql_records"].fillna(0)
    ).all()
)

print("\n4. Monthly cost comparison")
monthly_costs["difference"] = (
    monthly_costs["csv_cost"] - monthly_costs["sql_cost"]
)
print(monthly_costs.to_string(index=False))

print("\n5. Service-wise cost comparison")
service_costs["difference"] = (
    service_costs["csv_cost"] - service_costs["sql_cost"]
)
print(service_costs.to_string(index=False))

connection.close()

print("\nReconciliation script completed.")
