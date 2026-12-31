import sqlite3


class Solution:
    query = """
WITH policies AS (
    SELECT tiv_2016, COUNT(*) OVER (PARTITION BY tiv_2015) AS investments,
           COUNT(*) OVER (PARTITION BY lat, lon) AS locations
    FROM Insurance
)
SELECT ROUND(SUM(tiv_2016), 2) AS tiv_2016 FROM policies
WHERE investments > 1 AND locations = 1
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Insurance (pid, tiv_2015, tiv_2016, lat, lon)")
        db.executemany("INSERT INTO Insurance VALUES (?, ?, ?, ?, ?)", [[1, 10, 5, 10, 10], [2, 20, 20, 20, 20], [3, 10, 30, 20, 20], [4, 10, 40, 40, 40]])
        assert sorted(self.solve(db)) == [(45.0,)]
        db.close()
