import pandas as pd
from pathlib import Path

PLAYERS_PATH = Path("data/cleaned/players_cleaned.csv")
GAMES_PATH = Path("data/cleaned/games_cleaned.csv")
OUTPUT_PATH = Path("data/cleaned/player_game_stats_cleaned.csv")

def merge_players_games():
    players = pd.read_csv(PLAYERS_PATH)
    games = pd.read_csv(GAMES_PATH)

    if "player_name" in games.columns and "player_name" in players.columns:
        if "player_id" in players.columns:
            merged = games.merge(
                players[["player_name", "player_id"]],
                how="left",
                on="player_name"
            )
        else:
            merged = games
    else:
        merged = games

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(OUTPUT_PATH, index=False)
    return merged

if __name__ == "__main__":
    merge_players_games()
    print("Merged player-game stats saved to", OUTPUT_PATH)
