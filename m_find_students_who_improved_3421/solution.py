import sqlite3


class Solution:
    query = """
WITH history AS (
    SELECT student_id, subject, score AS latest_score,
           FIRST_VALUE(score) OVER (PARTITION BY student_id, subject ORDER BY exam_date) AS first_score,
           ROW_NUMBER() OVER (PARTITION BY student_id, subject ORDER BY exam_date DESC) AS rn
    FROM Scores
)
SELECT student_id, subject, first_score, latest_score FROM history
WHERE rn = 1 AND latest_score > first_score ORDER BY student_id, subject
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Scores (student_id, subject, score, exam_date)")
        db.executemany("INSERT INTO Scores VALUES (?, ?, ?, ?)", [[101, 'Math', 70, '2023-01-15'], [101, 'Math', 85, '2023-02-15'], [101, 'Physics', 65, '2023-01-15'], [101, 'Physics', 60, '2023-02-15'], [102, 'Math', 80, '2023-01-15'], [102, 'Math', 85, '2023-02-15'], [103, 'Math', 90, '2023-01-15'], [104, 'Physics', 75, '2023-01-15'], [104, 'Physics', 85, '2023-02-15']])
        assert sorted(self.solve(db)) == [(101, 'Math', 70, 85), (102, 'Math', 80, 85), (104, 'Physics', 75, 85)]
        db.close()
