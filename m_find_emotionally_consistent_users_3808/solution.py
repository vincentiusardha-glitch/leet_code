import sqlite3


class Solution:
    query = """
WITH totals AS (
    SELECT user_id, COUNT(*) AS total FROM reactions GROUP BY user_id HAVING COUNT(DISTINCT content_id) >= 5
)
SELECT user_id, reaction AS dominant_reaction, ROUND(1.0 * COUNT(*) / total, 2) AS reaction_ratio
FROM totals JOIN reactions USING (user_id) GROUP BY user_id, reaction, total
HAVING 5 * COUNT(*) >= 3 * total ORDER BY reaction_ratio DESC, user_id
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE reactions (user_id, content_id, reaction)")
        db.executemany("INSERT INTO reactions VALUES (?, ?, ?)", [[1, 101, 'like'], [1, 102, 'like'], [1, 103, 'like'], [1, 104, 'wow'], [1, 105, 'like'], [2, 201, 'like'], [2, 202, 'wow'], [2, 203, 'sad'], [2, 204, 'like'], [2, 205, 'wow'], [3, 301, 'love'], [3, 302, 'love'], [3, 303, 'love'], [3, 304, 'love'], [3, 305, 'love']])
        assert sorted(self.solve(db)) == [(1, 'like', 0.8), (3, 'love', 1.0)]
        db.close()
