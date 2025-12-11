import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/game_logs_raw.csv")
CLEANED_PATH = Path("data/cleaned/games_cleaned.csv")

def clean_games():
    df = pd.read_csv(RAW_PATH)

    df.columns = df.columns.str.lower().str.replace(" ", "_")

    if "game_date" in df.columns:
        df["game_date"] = pd.to_datetime(df["game_date"])

    CLEANED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEANED_PATH, index=False)
    return df

if __name__ == "__main__":
    clean_games()
    print("Games cleaned and saved to", CLEANED_PATH)
