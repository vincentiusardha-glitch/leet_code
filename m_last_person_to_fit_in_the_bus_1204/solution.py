import sqlite3


class Solution:
    query = """
WITH line AS (
    SELECT person_name, turn, SUM(weight) OVER (ORDER BY turn) AS total FROM Queue
)
SELECT person_name FROM line WHERE total <= 1000 ORDER BY turn DESC LIMIT 1
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Queue (person_id, person_name, weight, turn)")
        db.executemany("INSERT INTO Queue VALUES (?, ?, ?, ?)", [[5, 'Alice', 250, 1], [4, 'Bob', 175, 5], [3, 'Alex', 350, 2], [6, 'John Cena', 400, 3], [1, 'Winston', 500, 6], [2, 'Marie', 200, 4]])
        assert sorted(self.solve(db)) == [('John Cena',)]
        db.close()
