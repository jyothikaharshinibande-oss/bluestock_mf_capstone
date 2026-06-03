from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw")

csv_files = sorted(RAW_PATH.glob("*.csv"))

print("=" * 80)
print(f"TOTAL DATASETS FOUND: {len(csv_files)}")
print("=" * 80)

summary = []

for file in csv_files:

    print("\n" + "=" * 80)
    print(f"DATASET: {file.name}")
    print("=" * 80)

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nHead:")
    print(df.head())

    summary.append({
        "dataset": file.name,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicate_rows": df.duplicated().sum()
    })

summary_df = pd.DataFrame(summary)

print("\n")
print("=" * 80)
print("DATASET SUMMARY")
print("=" * 80)

print(summary_df)