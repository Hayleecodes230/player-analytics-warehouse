-- 1. VIEW ALL PLAYERS

SELECT *
FROM players;


-- 2. VIEW ALL MATCHES

SELECT *
FROM matches;


-- 3. TOTAL MATCHES PLAYED BY EACH PLAYER

SELECT
    p.player_name,
    COUNT(*) AS matches_played

FROM player_match_stats AS s

JOIN players AS p
    ON s.player_id = p.player_id

GROUP BY p.player_name

ORDER BY matches_played DESC;


-- 4. TOTAL KILLS BY PLAYER

SELECT
    p.player_name,
    SUM(s.kills) AS total_kills

FROM player_match_stats AS s

JOIN players AS p
    ON s.player_id = p.player_id

GROUP BY p.player_name

ORDER BY total_kills DESC;


-- 5. PLAYER WIN RATE

SELECT
    p.player_name,

    COUNT(*) AS matches_played,

    SUM(
        CASE WHEN s.result = 'Win'
        THEN 1 ELSE 0 END
    ) AS wins,

    ROUND(
        100.0 * SUM(
            CASE WHEN s.result = 'Win'
            THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS win_rate

FROM player_match_stats AS s

JOIN players AS p
    ON s.player_id = p.player_id

GROUP BY p.player_name

ORDER BY win_rate DESC;


-- 6. KILL/DEATH RATIO

SELECT
    p.player_name,

    SUM(s.kills) AS total_kills,

    SUM(s.deaths) AS total_deaths,

    ROUND(
        SUM(s.kills)::NUMERIC /
        NULLIF(SUM(s.deaths), 0),
        2
    ) AS kd_ratio

FROM player_match_stats AS s

JOIN players AS p
    ON s.player_id = p.player_id

GROUP BY p.player_name

ORDER BY kd_ratio DESC;


-- 7. TOTAL ASSISTS

SELECT
    p.player_name,
    SUM(s.assists) AS total_assists

FROM player_match_stats AS s

JOIN players AS p
    ON s.player_id = p.player_id

GROUP BY p.player_name

ORDER BY total_assists DESC;