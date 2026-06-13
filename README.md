# Mutual Fund Analytics Capstone Project

## Overview

The Mutual Fund Analytics project is an end-to-end financial analytics solution developed as part of the Bluestock Fintech Capstone Program. The project focuses on analyzing mutual fund performance, investor behavior, industry trends, and risk metrics using Python, SQLite, Power BI, and advanced analytics techniques.

The solution includes data ingestion, cleaning, ETL processing, exploratory data analysis, performance measurement, risk assessment, recommendation systems, and interactive business intelligence dashboards.

---

## Project Objectives

* Analyze mutual fund industry growth and trends.
* Measure scheme performance using financial metrics.
* Evaluate investor transaction behavior.
* Calculate portfolio and market risk metrics.
* Develop a mutual fund recommendation engine.
* Build an interactive Power BI dashboard.

---

## Technology Stack

### Programming & Analytics

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly

### Database

* SQLite

### Business Intelligence

* Power BI

### Development Environment

* Jupyter Notebook
* VS Code
* Git & GitHub

---

## Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── db/
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── compute_metrics.py
│   ├── live_nav_fetch.py
│   └── recommender.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── dashboard/
│   └── bluestock_mf_dashboard.pbix
│
├── reports/
│   ├── Final_Report.pdf
│   └── Presentation.pptx
│
└── README.md
```

---

## Datasets Used

| Dataset               | Description                  |
| --------------------- | ---------------------------- |
| Fund Master           | Mutual fund scheme details   |
| NAV History           | Daily NAV records            |
| AUM by Fund House     | Assets under management      |
| Monthly SIP Inflows   | SIP investment trends        |
| Category Inflows      | Category-wise net inflows    |
| Industry Folio Count  | Investor folio statistics    |
| Scheme Performance    | Fund performance metrics     |
| Investor Transactions | Investor transaction records |
| Portfolio Holdings    | Fund portfolio allocations   |
| Benchmark Indices     | Market benchmark data        |

---

## ETL Pipeline

### Extract

* Loaded raw CSV datasets using Pandas.

### Transform

* Removed duplicate records.
* Standardized date formats.
* Handled missing values.
* Validated data quality.

### Load

* Stored cleaned datasets in SQLite database.
* Generated processed analytical datasets.

---

## Exploratory Data Analysis

The EDA phase focused on:

* NAV Trend Analysis
* AUM Growth Analysis
* SIP Inflow Analysis
* Category Inflow Trends
* Investor Demographics
* State-wise Investment Analysis
* Portfolio Sector Allocation
* Correlation Analysis

---

## Performance Analytics

The following financial metrics were calculated:

### CAGR

Annualized growth rate of mutual fund returns.

### Volatility

Measures fluctuations in daily returns.

### Sharpe Ratio

Measures risk-adjusted returns.

### Beta

Measures fund sensitivity to benchmark movements.

### Maximum Drawdown

Measures largest observed portfolio decline.

### Value at Risk (VaR)

Measures potential downside risk at 95% confidence.

---

## Advanced Analytics

### Historical VaR & CVaR

Calculated downside risk and expected shortfall.

### Rolling Sharpe Ratio

Evaluated consistency of risk-adjusted returns.

### Investor Cohort Analysis

Analyzed investor groups by first investment year.

### SIP Continuity Analysis

Identified investors at risk of SIP discontinuation.

### Sector Concentration Analysis (HHI)

Measured portfolio diversification levels.

### Recommendation Engine

Generated mutual fund recommendations based on risk profile and performance metrics.

---

## Power BI Dashboard

The dashboard consists of four interactive pages:

### 1. Industry Overview

* Total AUM
* SIP Inflows
* Folios
* Scheme Count

### 2. Fund Performance

* Return vs Risk Analysis
* NAV Trends
* Fund Comparison

### 3. Investor Analytics

* Investor Demographics
* State-wise Investments
* Transaction Analysis

### 4. SIP & Market Trends

* SIP Growth Trends
* Benchmark Comparison
* Category Inflows

---

## Key Insights

* SIP inflows demonstrated steady growth throughout the analysis period.
* Equity-oriented schemes generated strong long-term performance.
* Certain schemes exhibited higher downside risk based on VaR analysis.
* Investor participation increased significantly across multiple cohorts.
* Portfolio concentration varied across mutual fund categories.

---

## How to Run

### Clone Repository

```bash
git clone <repository_url>
cd bluestock_mf_capstone
```

### Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn plotly sqlite3
```

### Run ETL Pipeline

```bash
python scripts/etl_pipeline.py
```

### Generate Performance Metrics

```bash
python scripts/compute_metrics.py
```

### Run Recommendation Engine

```bash
python scripts/recommender.py
```

---

## Deliverables

* ETL Pipeline
* SQLite Database
* EDA Notebook
* Performance Analytics
* Advanced Analytics
* Power BI Dashboard
* Final Report
* Presentation

---

## Author

**Jyoo**

Bluestock Fintech – Mutual Fund Analytics Capstone Project

June 2026
