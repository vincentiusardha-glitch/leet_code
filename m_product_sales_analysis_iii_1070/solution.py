import sqlite3


class Solution:
    query = """
SELECT product_id, year AS first_year, quantity, price FROM Sales
WHERE (product_id, year) IN (
    SELECT product_id, MIN(year) FROM Sales GROUP BY product_id
)
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Sales (sale_id, product_id, year, quantity, price)")
        db.executemany("INSERT INTO Sales VALUES (?, ?, ?, ?, ?)", [[1, 100, 2008, 10, 5000], [2, 100, 2009, 12, 5000], [7, 200, 2011, 15, 9000]])
        assert sorted(self.solve(db)) == [(100, 2008, 10, 5000), (200, 2011, 15, 9000)]
        db.close()
