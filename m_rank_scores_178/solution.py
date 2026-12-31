import sqlite3


class Solution:
    query = """
SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) AS `rank`
FROM Scores ORDER BY score DESC
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Scores (id, score)")
        db.executemany("INSERT INTO Scores VALUES (?, ?)", [[1, 3.5], [2, 3.65], [3, 4.0], [4, 3.85], [5, 4.0], [6, 3.65]])
        assert self.solve(db) == [(4.0, 1), (4.0, 1), (3.85, 2), (3.65, 3), (3.65, 3), (3.5, 4)]
        db.close()
