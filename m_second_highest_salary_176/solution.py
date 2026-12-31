import sqlite3


class Solution:
    query = """
SELECT (SELECT DISTINCT salary FROM Employee ORDER BY salary DESC LIMIT 1 OFFSET 1) AS SecondHighestSalary
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, salary)")
        db.executemany("INSERT INTO Employee VALUES (?, ?)", [[1, 100], [2, 200], [3, 300]])
        assert sorted(self.solve(db)) == [(200,)]
        db.execute("INSERT INTO Employee SELECT 9, MAX(salary) FROM Employee")
        assert self.solve(db) == [(200,)]
        db.close()
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, salary)")
        db.executemany("INSERT INTO Employee VALUES (?, ?)", [[1, 100]])
        assert sorted(self.solve(db)) == [(None,)]
        db.execute("INSERT INTO Employee SELECT 9, MAX(salary) FROM Employee")
        assert self.solve(db) == [(None,)]
        db.close()
