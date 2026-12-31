import sqlite3


class Solution:
    query = """
WITH stats AS (
    SELECT book_id, MAX(session_rating) - MIN(session_rating) AS rating_spread,
           AVG(CASE WHEN session_rating <= 2 OR session_rating >= 4 THEN 1.0 ELSE 0.0 END) AS fraction
    FROM reading_sessions GROUP BY book_id
    HAVING COUNT(*) >= 5 AND MIN(session_rating) <= 2 AND MAX(session_rating) >= 4
)
SELECT book_id, title, author, genre, pages, rating_spread, ROUND(fraction, 2) AS polarization_score
FROM stats JOIN books USING (book_id) WHERE fraction >= 0.6 ORDER BY polarization_score DESC, title DESC
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE books (book_id, title, author, genre, pages)")
        db.executemany("INSERT INTO books VALUES (?, ?, ?, ?, ?)", [[1, 'The Great Gatsby', 'F. Scott', 'Fiction', 180], [2, 'To Kill a Mockingbird', 'Harper Lee', 'Fiction', 281], [3, 1984, 'George Orwell', 'Dystopian', 328], [4, 'Pride and Prejudice', 'Jane Austen', 'Romance', 432], [5, 'The Catcher in the Rye', 'J.D. Salinger', 'Fiction', 277]])
        db.execute("CREATE TABLE reading_sessions (session_id, book_id, reader_name, pages_read, session_rating)")
        db.executemany("INSERT INTO reading_sessions VALUES (?, ?, ?, ?, ?)", [[1, 1, 'Alice', 50, 5], [2, 1, 'Bob', 60, 1], [3, 1, 'Carol', 40, 4], [4, 1, 'David', 30, 2], [5, 1, 'Emma', 45, 5], [6, 2, 'Frank', 80, 4], [7, 2, 'Grace', 70, 4], [8, 2, 'Henry', 90, 5], [9, 2, 'Ivy', 60, 4], [10, 2, 'Jack', 75, 4], [11, 3, 'Kate', 100, 2], [12, 3, 'Liam', 120, 1], [13, 3, 'Mia', 80, 2], [14, 3, 'Noah', 90, 1], [15, 3, 'Olivia', 110, 4], [16, 3, 'Paul', 95, 5], [17, 4, 'Quinn', 150, 3], [18, 4, 'Ruby', 140, 3], [19, 5, 'Sam', 80, 1], [20, 5, 'Tara', 70, 2]])
        assert sorted(self.solve(db)) == [(1, 'The Great Gatsby', 'F. Scott', 'Fiction', 180, 4, 1.0), (3, 1984, 'George Orwell', 'Dystopian', 328, 4, 1.0)]
        db.close()
