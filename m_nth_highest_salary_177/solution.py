import sqlite3


class Solution:
    query = """
CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
    RETURN (
        SELECT MAX(salary)
        FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS pos FROM Employee) AS ranked
        WHERE pos = N
    );
END
"""

    def solve(self, db: sqlite3.Connection, n: int) -> list[tuple]:
        # SQLite executes the scalar body of the MySQL function.
        body = self.query.split("RETURN (")[1].split(");")[0]
        return db.execute(body.replace("pos = N", "pos = ?"), (n,)).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, salary)")
        db.executemany("INSERT INTO Employee VALUES (?, ?)", [[1, 100], [2, 200], [3, 300]])
        assert sorted(self.solve(db, 2)) == [(200,)]
        assert self.solve(db, 0) == [(None,)]
        db.close()
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, salary)")
        db.executemany("INSERT INTO Employee VALUES (?, ?)", [[1, 100]])
        assert sorted(self.solve(db, 2)) == [(None,)]
        assert self.solve(db, 0) == [(None,)]
        db.close()
