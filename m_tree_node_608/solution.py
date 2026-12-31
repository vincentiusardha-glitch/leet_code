import sqlite3


class Solution:
    query = """
SELECT id, CASE WHEN p_id IS NULL THEN 'Root'
    WHEN id IN (SELECT p_id FROM Tree) THEN 'Inner'
    ELSE 'Leaf' END AS type
FROM Tree
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Tree (id, p_id)")
        db.executemany("INSERT INTO Tree VALUES (?, ?)", [[1, None], [2, 1], [3, 1], [4, 2], [5, 2]])
        assert sorted(self.solve(db)) == [(1, 'Root'), (2, 'Inner'), (3, 'Leaf'), (4, 'Leaf'), (5, 'Leaf')]
        db.close()
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Tree (id, p_id)")
        db.executemany("INSERT INTO Tree VALUES (?, ?)", [[1, None]])
        assert sorted(self.solve(db)) == [(1, 'Root')]
        db.close()
