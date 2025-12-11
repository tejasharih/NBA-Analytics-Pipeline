# NBA Analytics Pipeline

This repository implements an end‑to‑end NBA analytics pipeline:

- ETL of multi‑source basketball data (Kaggle + API)
- Loading into a relational database
- Feature engineering in SQL and Python
- Machine‑learning models for player performance prediction
- Basic visualizations of results

## Repository Structure

- `data/raw/` – input CSVs (e.g., `player_stats_raw.csv`, `game_logs_raw.csv`)
- `data/cleaned/` – cleaned CSVs after ETL
- `database/` – SQL schema, data‑load scripts, queries, and indexing tests
- `code/etl/` – Python ETL scripts for cleaning and merging data
- `code/sql_interface/` – utilities for interacting with the SQL database
- `code/feature_engineering/` – rolling averages, advanced metrics, feature tables
- `code/modeling/` – model training and evaluation
- `code/visualizations/` – plotting scripts
- `visuals/` – exported figures
- `report/` – final report PDF and notes

## Quick Start

```bash
pip install -r requirements.txt

# Run ETL
python code/etl/etl_pipeline.py

# Create database and load cleaned data
python code/sql_interface/create_schema.py
python code/sql_interface/load_into_db.py

# Build feature table
python code/feature_engineering/build_feature_table.py

# Train and evaluate models
python code/modeling/train_models.py
python code/modeling/evaluate_models.py
```

Replace the placeholder report in `report/` with the final `Final_Report.pdf` produced for the course.
