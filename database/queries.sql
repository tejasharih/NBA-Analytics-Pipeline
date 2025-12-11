SELECT player_id, AVG(points) AS avg_points
FROM PlayerGameStats
GROUP BY player_id
ORDER BY avg_points DESC
LIMIT 10;
