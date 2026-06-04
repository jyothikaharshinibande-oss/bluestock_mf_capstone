import pandas as pd

print("="*60)
print("DAY 2 DATA CLEANING")
print("="*60)

# -------------------------
# LOAD FILES
# -------------------------

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")
aum = pd.read_csv("data/raw/03_aum_by_fund_house.csv")
sip = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")
category = pd.read_csv("data/raw/05_category_inflows.csv")
folio = pd.read_csv("data/raw/06_industry_folio_count.csv")
performance = pd.read_csv("data/raw/07_scheme_performance.csv")
transactions = pd.read_csv("data/raw/08_investor_transactions.csv")
holdings = pd.read_csv("data/raw/09_portfolio_holdings.csv")
benchmark = pd.read_csv("data/raw/10_benchmark_indices.csv")

print("All datasets loaded successfully")
print("\nCleaning NAV History...")

nav_history["date"] = pd.to_datetime(nav_history["date"])

nav_history = nav_history.sort_values(
    ["amfi_code", "date"]
)

nav_history["nav"] = nav_history.groupby(
    "amfi_code"
)["nav"].ffill()

nav_history = nav_history.drop_duplicates()

nav_history = nav_history[
    nav_history["nav"] > 0
]

print("NAV History Cleaned")
print("\nCleaning Investor Transactions...")

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)

transactions["transaction_type"] = (
    transactions["transaction_type"]
    .str.strip()
    .str.title()
)

transactions = transactions[
    transactions["amount_inr"] > 0
]

valid_kyc = ["Verified", "Pending"]

transactions = transactions[
    transactions["kyc_status"].isin(valid_kyc)
]

print("Investor Transactions Cleaned")
print("\nCleaning Scheme Performance...")

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:
    performance[col] = pd.to_numeric(
        performance[col],
        errors="coerce"
    )

performance = performance.dropna()

performance = performance[
    performance["expense_ratio_pct"].between(
        0.1,
        2.5
    )
]

print("Scheme Performance Cleaned")
print("\nSaving Cleaned Files...")

nav_history.to_csv(
    "data/processed/02_nav_history_cleaned.csv",
    index=False
)

transactions.to_csv(
    "data/processed/08_investor_transactions_cleaned.csv",
    index=False
)

performance.to_csv(
    "data/processed/07_scheme_performance_cleaned.csv",
    index=False
)

print("Files Saved")
fund_master.to_csv(
    "data/processed/01_fund_master_cleaned.csv",
    index=False
)

aum.to_csv(
    "data/processed/03_aum_by_fund_house_cleaned.csv",
    index=False
)

sip.to_csv(
    "data/processed/04_monthly_sip_inflows_cleaned.csv",
    index=False
)

category.to_csv(
    "data/processed/05_category_inflows_cleaned.csv",
    index=False
)

folio.to_csv(
    "data/processed/06_industry_folio_count_cleaned.csv",
    index=False
)

holdings.to_csv(
    "data/processed/09_portfolio_holdings_cleaned.csv",
    index=False
)

benchmark.to_csv(
    "data/processed/10_benchmark_indices_cleaned.csv",
    index=False
)

print("\nAll cleaned datasets saved")