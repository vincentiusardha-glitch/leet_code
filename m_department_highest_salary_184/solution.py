import sqlite3


class Solution:
    query = """
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee e JOIN Department d ON e.departmentId = d.id
JOIN (SELECT departmentId, MAX(salary) AS best FROM Employee GROUP BY departmentId) m
ON e.departmentId = m.departmentId AND e.salary = m.best
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Employee (id, name, salary, departmentId)")
        db.executemany("INSERT INTO Employee VALUES (?, ?, ?, ?)", [[1, 'Joe', 70000, 1], [2, 'Jim', 90000, 1], [3, 'Henry', 80000, 2], [4, 'Sam', 60000, 2], [5, 'Max', 90000, 1]])
        db.execute("CREATE TABLE Department (id, name)")
        db.executemany("INSERT INTO Department VALUES (?, ?)", [[1, 'IT'], [2, 'Sales']])
        assert sorted(self.solve(db)) == [('IT', 'Jim', 90000), ('IT', 'Max', 90000), ('Sales', 'Henry', 80000)]
        db.close()
