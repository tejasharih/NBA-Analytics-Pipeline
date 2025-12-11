from .clean_players import clean_players
from .clean_games import clean_games
from .merge_datasets import merge_players_games

def run_etl():
    clean_players()
    clean_games()
    merge_players_games()

if __name__ == "__main__":
    run_etl()
    print("ETL pipeline completed.")
