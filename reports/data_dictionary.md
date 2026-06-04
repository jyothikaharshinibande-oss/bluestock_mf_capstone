# Data Dictionary

## 01_fund_master.csv

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | Integer | Unique AMFI Scheme Code |
| fund_house | Text | Fund House Name |
| scheme_name | Text | Mutual Fund Scheme |
| category | Text | Fund Category |
| sub_category | Text | Fund Sub Category |

---

## 02_nav_history.csv

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | Integer | Scheme Code |
| date | Date | NAV Date |
| nav | Float | Net Asset Value |