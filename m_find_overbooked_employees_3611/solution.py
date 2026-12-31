import sqlite3
from datetime import date


class Solution:
    query = """
WITH heavy AS (
    SELECT employee_id, YEARWEEK(meeting_date, 3) AS week_id FROM meetings
    GROUP BY employee_id, week_id HAVING SUM(duration_hours) > 20
)
SELECT employee_id, employee_name, department, COUNT(*) AS meeting_heavy_weeks
FROM heavy JOIN employees USING (employee_id) GROUP BY employee_id, employee_name, department
HAVING COUNT(*) >= 2 ORDER BY meeting_heavy_weeks DESC, employee_name
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.create_function("DATEDIFF", 2, lambda a, b: (date.fromisoformat(a) - date.fromisoformat(b)).days)
        db.create_function("YEARWEEK", 2, lambda a, mode: date.fromisoformat(a).strftime("%G%V"))
        db.execute("CREATE TABLE employees (employee_id, employee_name, department)")
        db.executemany("INSERT INTO employees VALUES (?, ?, ?)", [[1, 'Alice Johnson', 'Engineering'], [2, 'Bob Smith', 'Marketing'], [3, 'Carol Davis', 'Sales'], [4, 'David Wilson', 'Engineering'], [5, 'Emma Brown', 'HR']])
        db.execute("CREATE TABLE meetings (meeting_id, employee_id, meeting_date, meeting_type, duration_hours)")
        db.executemany("INSERT INTO meetings VALUES (?, ?, ?, ?, ?)", [[1, 1, '2023-06-05', 'Team', 8.0], [2, 1, '2023-06-06', 'Client', 6.0], [3, 1, '2023-06-07', 'Training', 7.0], [4, 1, '2023-06-12', 'Team', 12.0], [5, 1, '2023-06-13', 'Client', 9.0], [6, 2, '2023-06-05', 'Team', 15.0], [7, 2, '2023-06-06', 'Client', 8.0], [8, 2, '2023-06-12', 'Training', 10.0], [9, 3, '2023-06-05', 'Team', 4.0], [10, 3, '2023-06-06', 'Client', 3.0], [11, 4, '2023-06-05', 'Team', 25.0], [12, 4, '2023-06-19', 'Client', 22.0], [13, 5, '2023-06-05', 'Training', 2.0]])
        assert sorted(self.solve(db)) == [(1, 'Alice Johnson', 'Engineering', 2), (4, 'David Wilson', 'Engineering', 2)]
        db.close()
