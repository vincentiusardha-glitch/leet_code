import sqlite3


class Solution:
    query = """
SELECT CASE WHEN id % 2 = 0 THEN id - 1
    WHEN id < (SELECT MAX(id) FROM Seat) THEN id + 1
    ELSE id END AS id, student
FROM Seat ORDER BY id
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Seat (id, student)")
        db.executemany("INSERT INTO Seat VALUES (?, ?)", [[1, 'Abbot'], [2, 'Doris'], [3, 'Emerson'], [4, 'Green'], [5, 'Jeames']])
        assert sorted(self.solve(db)) == [(1, 'Doris'), (2, 'Abbot'), (3, 'Green'), (4, 'Emerson'), (5, 'Jeames')]
        db.close()
