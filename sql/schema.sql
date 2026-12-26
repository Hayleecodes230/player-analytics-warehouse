
-- TABLE 1: Store player information
CREATE TABLE IF NOT EXISTS players (
    player_id INTEGER PRIMARY KEY,
    player_name VARCHAR(100) NOT NULL,
    region VARCHAR(20) NOT NULL
);

-- TABLE 2: Store match information
CREATE TABLE IF NOT EXISTS matches (
    match_id INTEGER PRIMARY KEY,
    match_date DATE NOT NULL,
    game_mode VARCHAR(50) NOT NULL,
    duration_minutes INTEGER NOT NULL
);

-- TABLE 3: Store individual player performance
CREATE TABLE IF NOT EXISTS player_match_stats (
    player_id INTEGER REFERENCES players(player_id),
    match_id INTEGER REFERENCES matches(match_id),
    result VARCHAR(10) NOT NULL,
    kills INTEGER NOT NULL,
    deaths INTEGER NOT NULL,
    assists INTEGER NOT NULL,
    PRIMARY KEY (player_id, match_id)
);
