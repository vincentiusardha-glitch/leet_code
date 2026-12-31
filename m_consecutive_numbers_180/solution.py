import sqlite3


class Solution:
    query = """
WITH pairs AS (
    SELECT num, LAG(num) OVER (ORDER BY id) AS prev_num,
           LAG(num, 2) OVER (ORDER BY id) AS older
    FROM Logs
)
SELECT DISTINCT num AS ConsecutiveNums FROM pairs WHERE num = prev_num AND num = older
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Logs (id, num)")
        db.executemany("INSERT INTO Logs VALUES (?, ?)", [[1, 1], [2, 1], [3, 1], [4, 2], [5, 1], [6, 2], [7, 2]])
        assert sorted(self.solve(db)) == [(1,)]
        db.close()
