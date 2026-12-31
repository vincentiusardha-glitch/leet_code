import sqlite3
from datetime import date


class Solution:
    query = """
WITH first_day AS (
    SELECT player_id, MIN(event_date) AS start_date FROM Activity GROUP BY player_id
)
SELECT ROUND(AVG(CASE WHEN a.player_id IS NULL THEN 0.0 ELSE 1.0 END), 2) AS fraction
FROM first_day f LEFT JOIN Activity a ON f.player_id = a.player_id
AND DATEDIFF(a.event_date, f.start_date) = 1
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.create_function("DATEDIFF", 2, lambda a, b: (date.fromisoformat(a) - date.fromisoformat(b)).days)
        db.execute("CREATE TABLE Activity (player_id, device_id, event_date, games_played)")
        db.executemany("INSERT INTO Activity VALUES (?, ?, ?, ?)", [[1, 2, '2016-03-01', 5], [1, 2, '2016-03-02', 6], [2, 3, '2017-06-25', 1], [3, 1, '2016-03-02', 0], [3, 4, '2018-07-03', 5]])
        assert sorted(self.solve(db)) == [(0.33,)]
        db.close()
