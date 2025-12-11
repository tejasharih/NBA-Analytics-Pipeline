import pandas as pd
from pathlib import Path

INPUT_PATH = Path("data/cleaned/player_game_stats_cleaned.csv")

def compute_rolling_averages(window=5):
    df = pd.read_csv(INPUT_PATH)
    required_cols = {"player_id", "game_date", "points"}
    if not required_cols.issubset(df.columns):
        return df

    df["game_date"] = pd.to_datetime(df["game_date"])
    df = df.sort_values(["player_id", "game_date"])

    df[f"points_rolling_{window}"] = (
        df.groupby("player_id")["points"]
        .rolling(window=window, min_periods=1)
        .mean()
        .reset_index(level=0, drop=True)
    )
    return df
