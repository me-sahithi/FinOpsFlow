
import sqlite3
import pandas as pd
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "data.csv"
SCHEMA_FILE = PROJECT_DIR / "sql" / "01_schema.sql"
DB_FILE = PROJECT_DIR / "cloud_billing.db"

EXPECTED_ROWS = 124275
EXPECTED_COST = 176460601.38


def main():
    print("Starting GCP Cloud Billing data loading...")

    if not DATA_FILE.is_file():
        raise FileNotFoundError(
            f"CSV data file not found: {DATA_FILE}"
        )

    if not SCHEMA_FILE.is_file():
        raise FileNotFoundError(
            f"SQL schema file not found: {SCHEMA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)
    print(f"CSV records loaded: {len(df):,}")

    with sqlite3.connect(DB_FILE) as connection:
        schema = SCHEMA_FILE.read_text(encoding="utf-8")
        connection.executescript(schema)

        connection.execute("DELETE FROM cloud_billing")

        df.to_sql(
            "cloud_billing",
            connection,
            if_exists="append",
            index=False
        )

        row_count = connection.execute(
            "SELECT COUNT(*) FROM cloud_billing"
        ).fetchone()[0]

        total_cost = connection.execute(
            'SELECT SUM("Unrounded Cost ($)") FROM cloud_billing'
        ).fetchone()[0]

        print("\n--- Database Validation Results ---")
        print(f"Expected rows: {EXPECTED_ROWS:,}")
        print(f"Actual rows: {row_count:,}")
        print(f"Expected cost: ${EXPECTED_COST:,.2f}")

        if total_cost is None:
            print("Actual cost: No cost value found")
        else:
            print(f"Actual cost: ${total_cost:,.2f}")

        row_count_valid = row_count == EXPECTED_ROWS

        cost_valid = (
            total_cost is not None
            and abs(total_cost - EXPECTED_COST) < 0.01
        )

        print(
            "Row count validation:",
            "PASS" if row_count_valid else "FAIL"
        )

        print(
            "Unrounded cost validation:",
            "PASS" if cost_valid else "FAIL"
        )

        if not row_count_valid or not cost_valid:
            raise ValueError(
                "Database validation failed. "
                f"Expected rows: {EXPECTED_ROWS}, actual rows: {row_count}. "
                f"Expected cost: {EXPECTED_COST}, actual cost: {total_cost}."
            )

        print("\nAll database validations passed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nERROR: {error}", file=sys.stderr)
        sys.exit(1)
