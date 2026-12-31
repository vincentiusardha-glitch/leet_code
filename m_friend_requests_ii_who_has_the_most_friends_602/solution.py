import sqlite3


class Solution:
    query = """
WITH people AS (
    SELECT requester_id AS id FROM RequestAccepted
    UNION ALL SELECT accepter_id FROM RequestAccepted
)
SELECT id, COUNT(*) AS num FROM people GROUP BY id ORDER BY num DESC LIMIT 1
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE RequestAccepted (requester_id, accepter_id, accept_date)")
        db.executemany("INSERT INTO RequestAccepted VALUES (?, ?, ?)", [[1, 2, '2016/06/03'], [1, 3, '2016/06/08'], [2, 3, '2016/06/08'], [3, 4, '2016/06/09']])
        assert sorted(self.solve(db)) == [(3, 3)]
        db.close()
