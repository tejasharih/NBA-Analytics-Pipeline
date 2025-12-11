CREATE TABLE IF NOT EXISTS Players (
    player_id INTEGER PRIMARY KEY,
    name TEXT,
    position TEXT,
    height INTEGER,
    birthdate DATE
);

CREATE TABLE IF NOT EXISTS Games (
    game_id INTEGER PRIMARY KEY,
    game_date DATE,
    home_team TEXT,
    away_team TEXT
);

CREATE TABLE IF NOT EXISTS PlayerGameStats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_id INTEGER,
    game_id INTEGER,
    points INTEGER,
    assists INTEGER,
    rebounds INTEGER,
    minutes REAL,
    FOREIGN KEY (player_id) REFERENCES Players(player_id),
    FOREIGN KEY (game_id) REFERENCES Games(game_id)
);

CREATE TABLE IF NOT EXISTS AdvancedMetrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_id INTEGER,
    season TEXT,
    ts_percent REAL,
    usg_percent REAL,
    offensive_rating REAL,
    defensive_rating REAL,
    FOREIGN KEY (player_id) REFERENCES Players(player_id)
);
