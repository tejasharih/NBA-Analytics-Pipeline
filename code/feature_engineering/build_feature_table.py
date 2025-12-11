from pathlib import Path
import pandas as pd
from .rolling_averages import compute_rolling_averages
from .advanced_metrics import add_advanced_metrics

OUTPUT_PATH = Path("data/cleaned/feature_table.csv")

def build_feature_table():
    df = compute_rolling_averages(window=5)
    df = add_advanced_metrics(df)

    numeric_cols = df.select_dtypes(include="number").columns
    df = df.dropna(subset=numeric_cols)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    return df

if __name__ == "__main__":
    build_feature_table()
    print("Feature table saved to", OUTPUT_PATH)
