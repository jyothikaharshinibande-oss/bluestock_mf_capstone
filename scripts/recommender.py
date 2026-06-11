import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

metrics = pd.read_csv(
    BASE_DIR /
    "data" /
    "processed" /
    "performance_metrics.csv"
)

recommended = metrics[
    (metrics["sharpe"] >
     metrics["sharpe"].median())

    &

    (metrics["volatility"] <
     metrics["volatility"].median())
].copy()

recommended["score"] = (

    recommended["sharpe"] * 0.5

    +

    recommended["cagr"] * 0.3

    -

    recommended["volatility"] * 0.2
)

recommended = recommended.sort_values(
    "score",
    ascending=False
)

recommended.to_csv(
    BASE_DIR /
    "data" /
    "processed" /
    "recommended_funds.csv",
    index=False
)

print("recommended_funds.csv generated successfully.")