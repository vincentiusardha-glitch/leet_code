import sqlite3


class Solution:
    query = """
SELECT name FROM Employee WHERE id IN (
    SELECT managerId FROM Employee GROUP BY managerId HAVING COUNT(*) >= 5
)
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, name, department, managerId)")
        db.executemany("INSERT INTO Employee VALUES (?, ?, ?, ?)", [[101, 'John', 'A', None], [102, 'Dan', 'A', 101], [103, 'James', 'A', 101], [104, 'Amy', 'A', 101], [105, 'Anne', 'A', 101], [106, 'Ron', 'B', 101]])
        assert sorted(self.solve(db)) == [('John',)]
        db.close()
