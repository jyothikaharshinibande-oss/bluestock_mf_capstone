import pandas as pd
import sqlite3
from pathlib import Path

# ==================================================
# PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DIR = BASE_DIR / "data" / "processed"

DB_DIR = BASE_DIR / "data" / "db"

DB_FILE = DB_DIR / "bluestock_mf.db"

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)

DB_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# ==================================================
# FILE MAPPING
# ==================================================

FILES = {

    "01_fund_master.csv":
        "01_fund_master_cleaned.csv",

    "02_nav_history.csv":
        "02_nav_history_cleaned.csv",

    "03_aum_by_fund_house.csv":
        "03_aum_by_fund_house_cleaned.csv",

    "04_monthly_sip_inflows.csv":
        "04_monthly_sip_inflows_cleaned.csv",

    "05_category_inflows.csv":
        "05_category_inflows_cleaned.csv",

    "06_industry_folio_count.csv":
        "06_industry_folio_count_cleaned.csv",

    "07_scheme_performance.csv":
        "07_scheme_performance_cleaned.csv",

    "08_investor_transactions.csv":
        "08_investor_transactions_cleaned.csv",

    "09_portfolio_holdings.csv":
        "09_portfolio_holdings_cleaned.csv",

    "10_benchmark_indices.csv":
        "10_benchmark_indices_cleaned.csv"
}

# ==================================================
# CLEANING FUNCTION
# ==================================================

def clean_dataframe(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove whitespace
    df.columns = [
        col.strip().lower()
        for col in df.columns
    ]

    # Clean string columns
    for col in df.select_dtypes(
        include="object"
    ).columns:

        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
        )

    return df


# ==================================================
# ETL PROCESS
# ==================================================

def process_files():

    print("\nStarting ETL Pipeline...\n")

    conn = sqlite3.connect(DB_FILE)

    for raw_file, clean_file in FILES.items():

        try:

            raw_path = (
                RAW_DIR / raw_file
            )

            processed_path = (
                PROCESSED_DIR / clean_file
            )

            print(
                f"Processing: {raw_file}"
            )

            # --------------------------
            # Extract
            # --------------------------

            df = pd.read_csv(
                raw_path
            )

            # --------------------------
            # Transform
            # --------------------------

            df = clean_dataframe(
                df
            )

            # --------------------------
            # Load CSV
            # --------------------------

            df.to_csv(
                processed_path,
                index=False
            )

            # --------------------------
            # Load SQLite
            # --------------------------

            table_name = (
                clean_file
                .replace("_cleaned.csv","")
            )

            df.to_sql(
                table_name,
                conn,
                if_exists="replace",
                index=False
            )

            print(
                f"Saved -> {clean_file}"
            )

        except Exception as e:

            print(
                f"Error processing {raw_file}"
            )

            print(e)

    conn.close()

    print(
        "\nETL Completed Successfully!"
    )


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    process_files()