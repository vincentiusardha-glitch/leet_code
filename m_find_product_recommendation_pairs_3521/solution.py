import sqlite3


class Solution:
    query = """
WITH pairs AS (
    SELECT a.product_id AS product1_id, b.product_id AS product2_id, COUNT(DISTINCT a.user_id) AS customer_count
    FROM ProductPurchases a JOIN ProductPurchases b ON a.user_id = b.user_id AND a.product_id < b.product_id
    GROUP BY a.product_id, b.product_id HAVING COUNT(DISTINCT a.user_id) >= 3
)
SELECT product1_id, product2_id, x.category AS product1_category, y.category AS product2_category, customer_count
FROM pairs JOIN ProductInfo x ON x.product_id = product1_id JOIN ProductInfo y ON y.product_id = product2_id
ORDER BY customer_count DESC, product1_id, product2_id
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n^2 log n)
        # Space Complexity: O(n^2)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE ProductPurchases (user_id, product_id, quantity)")
        db.executemany("INSERT INTO ProductPurchases VALUES (?, ?, ?)", [[1, 101, 2], [1, 102, 1], [1, 103, 3], [2, 101, 1], [2, 102, 5], [2, 104, 1], [3, 101, 2], [3, 103, 1], [3, 105, 4], [4, 101, 1], [4, 102, 1], [4, 103, 2], [4, 104, 3], [5, 102, 2], [5, 104, 1]])
        db.execute("CREATE TABLE ProductInfo (product_id, category, price)")
        db.executemany("INSERT INTO ProductInfo VALUES (?, ?, ?)", [[101, 'Electronics', 100], [102, 'Books', 20], [103, 'Clothing', 35], [104, 'Kitchen', 50], [105, 'Sports', 75]])
        assert sorted(self.solve(db)) == [(101, 102, 'Electronics', 'Books', 3), (101, 103, 'Electronics', 'Clothing', 3), (102, 104, 'Books', 'Kitchen', 3)]
        db.close()
