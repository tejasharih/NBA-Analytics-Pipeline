import pandas as pd
from pathlib import Path
from .db_utils import get_engine

PLAYERS_PATH = Path("data/cleaned/players_cleaned.csv")
GAMES_PATH = Path("data/cleaned/games_cleaned.csv")
STATS_PATH = Path("data/cleaned/player_game_stats_cleaned.csv")

def load_tables():
    engine = get_engine()

    players = pd.read_csv(PLAYERS_PATH)
    games = pd.read_csv(GAMES_PATH)
    stats = pd.read_csv(STATS_PATH)

    players.to_sql("Players", engine, if_exists="append", index=False)
    games.to_sql("Games", engine, if_exists="append", index=False)
    stats.to_sql("PlayerGameStats", engine, if_exists="append", index=False)

if __name__ == "__main__":
    load_tables()
    print("Cleaned CSVs loaded into database.")
