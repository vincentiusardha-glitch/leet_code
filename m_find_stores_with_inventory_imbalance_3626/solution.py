import sqlite3


class Solution:
    query = """
WITH stock AS (
    SELECT store_id, product_name AS most_exp_product, quantity,
           FIRST_VALUE(product_name) OVER w AS cheapest_product, FIRST_VALUE(quantity) OVER w AS low_qty,
           ROW_NUMBER() OVER (PARTITION BY store_id ORDER BY price DESC) AS rn,
           COUNT(*) OVER (PARTITION BY store_id) AS cnt
    FROM inventory WINDOW w AS (PARTITION BY store_id ORDER BY price)
)
SELECT store_id, store_name, location, most_exp_product, cheapest_product, ROUND(1.0 * low_qty / quantity, 2) AS imbalance_ratio
FROM stock JOIN stores USING (store_id) WHERE rn = 1 AND cnt >= 3 AND low_qty > quantity
ORDER BY imbalance_ratio DESC, store_name
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE stores (store_id, store_name, location)")
        db.executemany("INSERT INTO stores VALUES (?, ?, ?)", [[1, 'Downtown Tech', 'New York'], [2, 'Suburb Mall', 'Chicago'], [3, 'City Center', 'Los Angeles'], [4, 'Corner Shop', 'Miami'], [5, 'Plaza Store', 'Seattle']])
        db.execute("CREATE TABLE inventory (inventory_id, store_id, product_name, quantity, price)")
        db.executemany("INSERT INTO inventory VALUES (?, ?, ?, ?, ?)", [[1, 1, 'Laptop', 5, 999.99], [2, 1, 'Mouse', 50, 19.99], [3, 1, 'Keyboard', 25, 79.99], [4, 1, 'Monitor', 15, 299.99], [5, 2, 'Phone', 3, 699.99], [6, 2, 'Charger', 100, 25.99], [7, 2, 'Case', 75, 15.99], [8, 2, 'Headphones', 20, 149.99], [9, 3, 'Tablet', 2, 499.99], [10, 3, 'Stylus', 80, 29.99], [11, 3, 'Cover', 60, 39.99], [12, 4, 'Watch', 10, 299.99], [13, 4, 'Band', 25, 49.99], [14, 5, 'Camera', 8, 599.99], [15, 5, 'Lens', 12, 199.99]])
        assert sorted(self.solve(db)) == [(1, 'Downtown Tech', 'New York', 'Laptop', 'Mouse', 10.0), (2, 'Suburb Mall', 'Chicago', 'Phone', 'Case', 25.0), (3, 'City Center', 'Los Angeles', 'Tablet', 'Stylus', 40.0)]
        db.close()
