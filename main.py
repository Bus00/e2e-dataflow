
import os
import sqlite3
import yaml
import pandas as pd
#
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
#

from src.generate_data1 import main as generate_data
from src.extract2 import extract_data
from src.transform3 import transform_data
from src.validate4 import validate_data


# ---------------- CONFIG ----------------

def load_config():
    with open("config.yaml", "r") as f:
        return yaml.safe_load(f)


# ---------------- DATABASE ----------------

def load_to_db(df, db_path, table_name):
    print("💾 Loading data into database...")
    os.makedirs("data/db", exist_ok=True)

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

    print("✅ Data loaded into SQLite")


def run_sql_transform(db_path):
    print("📈 Running SQL transformations...")

    conn = sqlite3.connect(db_path)

    with open("sql/transformations.sql", "r") as f:
        sql_script = f.read()

    conn.executescript(sql_script)
    conn.close()

    print("✅ SQL transformations completed")


# ---------------- REPORTS ----------------

def export_reports(db_path, reports_dir):
    print("📊 Exporting reports...")
    os.makedirs(reports_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)

    df = pd.read_sql(
        "SELECT * FROM analytics_sales",
        conn
    )

    df.to_csv(f"{reports_dir}/analysis_report.csv", index=False)

    country = pd.read_sql(
        """
        SELECT country,
               SUM(total_revenue) as revenue
        FROM analytics_sales
        GROUP BY country
        """,
        conn
    )

    country.to_csv(f"{reports_dir}/country_revenue.csv", index=False)

    conn.close()

    print("✅ Reports exported")


# ---------------- PIPELINE ----------------

def run_pipeline():

    print("\n🚀 FULL DATAFLOW PIPELINE STARTED\n")

    config = load_config()

    # Step 1 — Generate Data
    generate_data()

    # Step 2 — Extract
    df = extract_data(config["paths"]["raw_data"])

    # Step 3 — Transform
    df = transform_data(df)

    # Step 4 — Validate
    validate_data(df)

    # Step 5 — Load DB
    load_to_db(
        df,
        config["paths"]["db_path"],
        config["tables"]["raw_table"]
    )

    # Step 6 — SQL Transform
    run_sql_transform(
        config["paths"]["db_path"]
    )

    # Step 7 — Reports
    export_reports(
        config["paths"]["db_path"],
        config["paths"]["reports_dir"]
    )

    print("\n✅ DATAFLOW PROJECT COMPLETED SUCCESSFULLY\n")


# ---------------- RUN ----------------

if __name__ == "__main__":
    run_pipeline()
