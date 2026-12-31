import sqlite3


class Solution:
    query = """
WITH reviews AS (
    SELECT employee_id, rating, ROW_NUMBER() OVER w AS rn, LEAD(rating) OVER w AS middle_rating,
           LEAD(rating, 2) OVER w AS oldest FROM performance_reviews
    WINDOW w AS (PARTITION BY employee_id ORDER BY review_date DESC)
)
SELECT employee_id, name, rating - oldest AS improvement_score FROM reviews JOIN employees USING (employee_id)
WHERE rn = 1 AND rating > middle_rating AND middle_rating > oldest ORDER BY improvement_score DESC, name
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE employees (employee_id, name)")
        db.executemany("INSERT INTO employees VALUES (?, ?)", [[1, 'Alice Johnson'], [2, 'Bob Smith'], [3, 'Carol Davis'], [4, 'David Wilson'], [5, 'Emma Brown']])
        db.execute("CREATE TABLE performance_reviews (review_id, employee_id, review_date, rating)")
        db.executemany("INSERT INTO performance_reviews VALUES (?, ?, ?, ?)", [[1, 1, '2023-01-15', 2], [2, 1, '2023-04-15', 3], [3, 1, '2023-07-15', 4], [4, 1, '2023-10-15', 5], [5, 2, '2023-02-01', 3], [6, 2, '2023-05-01', 2], [7, 2, '2023-08-01', 4], [8, 2, '2023-11-01', 5], [9, 3, '2023-03-10', 1], [10, 3, '2023-06-10', 2], [11, 3, '2023-09-10', 3], [12, 3, '2023-12-10', 4], [13, 4, '2023-01-20', 4], [14, 4, '2023-04-20', 4], [15, 4, '2023-07-20', 4], [16, 5, '2023-02-15', 3], [17, 5, '2023-05-15', 2]])
        assert sorted(self.solve(db)) == [(1, 'Alice Johnson', 2), (2, 'Bob Smith', 3), (3, 'Carol Davis', 2)]
        db.close()
