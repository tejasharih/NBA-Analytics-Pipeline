import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/player_stats_raw.csv")
CLEANED_PATH = Path("data/cleaned/players_cleaned.csv")

def clean_players():
    df = pd.read_csv(RAW_PATH)

    df.columns = df.columns.str.lower().str.replace(" ", "_")

    if "player_name" in df.columns:
        df["player_name"] = (
            df["player_name"]
            .astype(str)
            .str.replace(".", "", regex=False)
            .str.strip()
        )

    CLEANED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEANED_PATH, index=False)
    return df

if __name__ == "__main__":
    clean_players()
    print("Players cleaned and saved to", CLEANED_PATH)
