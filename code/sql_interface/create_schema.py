from pathlib import Path
from sqlalchemy import text
from .db_utils import get_engine

SCHEMA_PATH = Path("database/schema.sql")

def create_schema():
    engine = get_engine()
    sql = SCHEMA_PATH.read_text()
    with engine.begin() as conn:
        conn.execute(text(sql))

if __name__ == "__main__":
    create_schema()
    print("Database schema created.")
