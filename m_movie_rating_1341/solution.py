import sqlite3


class Solution:
    query = """
WITH reviewer AS (
    SELECT u.name AS results FROM Users u JOIN MovieRating r ON u.user_id = r.user_id
    GROUP BY u.user_id, u.name ORDER BY COUNT(*) DESC, u.name LIMIT 1
), movie AS (
    SELECT m.title AS results FROM Movies m JOIN MovieRating r ON m.movie_id = r.movie_id
    WHERE created_at >= '2020-02-01' AND created_at < '2020-03-01'
    GROUP BY m.movie_id, m.title ORDER BY AVG(r.rating) DESC, m.title LIMIT 1
)
SELECT results FROM reviewer UNION ALL SELECT results FROM movie
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Movies (movie_id, title)")
        db.executemany("INSERT INTO Movies VALUES (?, ?)", [[1, 'Avengers'], [2, 'Frozen 2'], [3, 'Joker']])
        db.execute("CREATE TABLE Users (user_id, name)")
        db.executemany("INSERT INTO Users VALUES (?, ?)", [[1, 'Daniel'], [2, 'Monica'], [3, 'Maria'], [4, 'James']])
        db.execute("CREATE TABLE MovieRating (movie_id, user_id, rating, created_at)")
        db.executemany("INSERT INTO MovieRating VALUES (?, ?, ?, ?)", [[1, 1, 3, '2020-01-12'], [1, 2, 4, '2020-02-11'], [1, 3, 2, '2020-02-12'], [1, 4, 1, '2020-01-01'], [2, 1, 5, '2020-02-17'], [2, 2, 2, '2020-02-01'], [2, 3, 2, '2020-03-01'], [3, 1, 3, '2020-02-22'], [3, 2, 4, '2020-02-25']])
        assert sorted(self.solve(db)) == [('Daniel',), ('Frozen 2',)]
        db.close()
