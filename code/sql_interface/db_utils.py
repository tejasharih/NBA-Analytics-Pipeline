from sqlalchemy import create_engine

DB_PATH = "nba_analytics.db"

def get_engine():
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)
