import sqlite3
from datetime import date


class Solution:
    query = """
WITH starts AS (
    SELECT patient_id, MIN(test_date) AS first_day FROM covid_tests WHERE result = 'Positive' GROUP BY patient_id
)
SELECT patient_id, patient_name, age, DATEDIFF(MIN(test_date), first_day) AS recovery_time
FROM starts JOIN patients USING (patient_id) JOIN covid_tests USING (patient_id)
WHERE result = 'Negative' AND test_date > first_day
GROUP BY patient_id, patient_name, age, first_day ORDER BY recovery_time, patient_name
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.create_function("DATEDIFF", 2, lambda a, b: (date.fromisoformat(a) - date.fromisoformat(b)).days)
        db.execute("CREATE TABLE patients (patient_id, patient_name, age)")
        db.executemany("INSERT INTO patients VALUES (?, ?, ?)", [[1, 'Alice Smith', 28], [2, 'Bob Johnson', 35], [3, 'Carol Davis', 42], [4, 'David Wilson', 31], [5, 'Emma Brown', 29]])
        db.execute("CREATE TABLE covid_tests (test_id, patient_id, test_date, result)")
        db.executemany("INSERT INTO covid_tests VALUES (?, ?, ?, ?)", [[1, 1, '2023-01-15', 'Positive'], [2, 1, '2023-01-25', 'Negative'], [3, 2, '2023-02-01', 'Positive'], [4, 2, '2023-02-05', 'Inconclusive'], [5, 2, '2023-02-12', 'Negative'], [6, 3, '2023-01-20', 'Negative'], [7, 3, '2023-02-10', 'Positive'], [8, 3, '2023-02-20', 'Negative'], [9, 4, '2023-01-10', 'Positive'], [10, 4, '2023-01-18', 'Positive'], [11, 5, '2023-02-15', 'Negative'], [12, 5, '2023-02-20', 'Negative']])
        assert sorted(self.solve(db)) == [(1, 'Alice Smith', 28, 10), (2, 'Bob Johnson', 35, 11), (3, 'Carol Davis', 42, 10)]
        db.close()
