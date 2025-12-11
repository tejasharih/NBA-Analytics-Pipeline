CREATE INDEX IF NOT EXISTS idx_playergamestats_player_id
ON PlayerGameStats(player_id);

CREATE INDEX IF NOT EXISTS idx_playergamestats_game_id
ON PlayerGameStats(game_id);
