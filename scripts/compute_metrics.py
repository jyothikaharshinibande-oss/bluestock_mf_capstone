import pandas as pd
import numpy as np
from pathlib import Path

# -----------------------------
# Paths
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "02_nav_history_cleaned.csv"
)

OUTPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "performance_metrics.csv"
)

# -----------------------------
# Load Data
# -----------------------------

print("Loading NAV history...")

nav = pd.read_csv(INPUT_FILE)

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(
    ["amfi_code", "date"]
)

# -----------------------------
# Daily Returns
# -----------------------------

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"]
    .pct_change()
)

# -----------------------------
# CAGR
# -----------------------------

def calculate_cagr(df):

    start_nav = df["nav"].iloc[0]

    end_nav = df["nav"].iloc[-1]

    years = len(df) / 252

    if years <= 0:
        return np.nan

    return (
        (end_nav / start_nav)
        ** (1 / years)
    ) - 1


# -----------------------------
# Volatility
# -----------------------------

def calculate_volatility(df):

    return (
        df["daily_return"].std()
        * np.sqrt(252)
    )


# -----------------------------
# Sharpe Ratio
# -----------------------------

RISK_FREE_RATE = 0.06

def calculate_sharpe(df):

    annual_return = (
        df["daily_return"].mean()
        * 252
    )

    annual_volatility = (
        df["daily_return"].std()
        * np.sqrt(252)
    )

    if annual_volatility == 0:
        return np.nan

    return (
        annual_return
        - RISK_FREE_RATE
    ) / annual_volatility


# -----------------------------
# Max Drawdown
# -----------------------------

def calculate_drawdown(df):

    cumulative = (
        1 + df["daily_return"]
    ).cumprod()

    rolling_max = cumulative.cummax()

    drawdown = (
        cumulative
        - rolling_max
    ) / rolling_max

    return drawdown.min()


# -----------------------------
# Market Return
# -----------------------------

market_return = (
    nav.groupby("date")
    ["daily_return"]
    .mean()
)

# -----------------------------
# Beta
# -----------------------------

def calculate_beta(df):

    merged = pd.merge(
        df[["date", "daily_return"]],
        market_return.reset_index(),
        on="date",
        suffixes=(
            "_fund",
            "_market"
        )
    )

    merged = merged.dropna()

    if len(merged) < 2:
        return np.nan

    covariance = np.cov(
        merged["daily_return_fund"],
        merged["daily_return_market"]
    )[0][1]

    variance = np.var(
        merged["daily_return_market"]
    )

    if variance == 0:
        return np.nan

    return covariance / variance


# -----------------------------
# Generate Metrics
# -----------------------------

print("Calculating metrics...")

records = []

for fund, group in nav.groupby(
    "amfi_code"
):

    group = group.dropna()

    if len(group) < 30:
        continue

    records.append({

        "amfi_code": fund,

        "cagr":
            calculate_cagr(group),

        "volatility":
            calculate_volatility(group),

        "sharpe":
            calculate_sharpe(group),

        "beta":
            calculate_beta(group),

        "max_drawdown":
            calculate_drawdown(group)

    })

# -----------------------------
# Create DataFrame
# -----------------------------

metrics_df = pd.DataFrame(records)

metrics_df = metrics_df.sort_values(
    "sharpe",
    ascending=False
)

# -----------------------------
# Save CSV
# -----------------------------

metrics_df.to_csv(
    OUTPUT_FILE,
    index=False
)

print(
    f"\nMetrics saved to:\n{OUTPUT_FILE}"
)

print("\nTop Funds")

print(
    metrics_df.head(10)
)