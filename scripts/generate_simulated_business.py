
import sqlite3
import pandas as pd
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "finopsflow.db"
OUTPUT_PATH = BASE_DIR / "outputs" / "simulated_business.csv"

random.seed(42)

departments = {
    "Engineering": ["Cloud Platform", "Application Development"],
    "Finance": ["Financial Systems", "Business Analytics"],
    "Operations": ["Cloud Operations", "Infrastructure"],
    "Marketing": ["Digital Marketing", "Customer Analytics"],
    "Research": ["Data Science", "AI Research"]
}

environments = ["Development", "Testing", "Production"]
owner_teams = [
    "Team Alpha", "Team Beta", "Team Gamma",
    "Team Delta", "Team Epsilon"
]

# Assign fixed cost centres to departments
cost_centers = {
    department: f"CC{101 + index}"
    for index, department in enumerate(departments)
}

connection = sqlite3.connect(DATABASE_PATH)

resources = pd.read_sql_query(
    "SELECT resource_id FROM dim_resource ORDER BY resource_id",
    connection
)

connection.close()

records = []

for index, resource in enumerate(resources["resource_id"], start=1):
    department = random.choice(list(departments.keys()))

    records.append({
        "business_id": f"BIZ{index:04d}",
        "resource_id": resource,
        "department": department,
        "business_unit": random.choice(departments[department]),
        "environment": random.choice(environments),
        "owner_team": random.choice(owner_teams),
        "cost_center": cost_centers[department],
        "allocation_percentage": 100.0,
        "data_label": "SIMULATED"
    })

simulated_df = pd.DataFrame(records)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
simulated_df.to_csv(OUTPUT_PATH, index=False)

# Validation
print("SIMULATED BUSINESS DATA GENERATION")
print("---------------------------------")
print("Total records:", len(simulated_df))
print("Unique resources:", simulated_df["resource_id"].nunique())
print("Unique business IDs:", simulated_df["business_id"].nunique())
print("Cost centres:", simulated_df["cost_center"].nunique())
print("Departments per cost centre:",
      simulated_df.groupby("cost_center")["department"].nunique().max())
print("Allocation percentage:",
      simulated_df["allocation_percentage"].min(),
      "to", simulated_df["allocation_percentage"].max())
print("Data label:", simulated_df["data_label"].unique())
print("Output file:", OUTPUT_PATH)
