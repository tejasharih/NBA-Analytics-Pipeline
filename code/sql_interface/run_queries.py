from pathlib import Path
from sqlalchemy import text
from .db_utils import get_engine

QUERIES_PATH = Path("database/queries.sql")

def run_queries():
    engine = get_engine()
    sql = QUERIES_PATH.read_text()
    with engine.begin() as conn:
        for stmt in sql.split(";"):
            s = stmt.strip()
            if s:
                conn.execute(text(s))

if __name__ == "__main__":
    run_queries()
    print("Queries executed.")
