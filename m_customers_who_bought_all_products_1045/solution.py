import sqlite3


class Solution:
    query = """
SELECT customer_id FROM Customer GROUP BY customer_id
HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM Product)
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Customer (customer_id, product_key)")
        db.executemany("INSERT INTO Customer VALUES (?, ?)", [[1, 5], [2, 6], [3, 5], [3, 6], [1, 6]])
        db.execute("CREATE TABLE Product (product_key)")
        db.executemany("INSERT INTO Product VALUES (?)", [[5], [6]])
        assert sorted(self.solve(db)) == [(1,), (3,)]
        db.close()
