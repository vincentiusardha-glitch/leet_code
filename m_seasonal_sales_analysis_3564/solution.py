import sqlite3


class Solution:
    query = """
WITH stats AS (
    SELECT CASE WHEN SUBSTR(sale_date, 6, 2) BETWEEN '03' AND '05' THEN 'Spring'
                WHEN SUBSTR(sale_date, 6, 2) BETWEEN '06' AND '08' THEN 'Summer'
                WHEN SUBSTR(sale_date, 6, 2) BETWEEN '09' AND '11' THEN 'Fall'
                ELSE 'Winter' END AS season, category, SUM(quantity) AS total_quantity,
           SUM(quantity * price) AS total_revenue
    FROM sales JOIN products USING (product_id) GROUP BY season, category
), ranked AS (
    SELECT stats.*, ROW_NUMBER() OVER (PARTITION BY season ORDER BY total_quantity DESC, total_revenue DESC, category) AS rn FROM stats
)
SELECT season, category, total_quantity, total_revenue FROM ranked WHERE rn = 1 ORDER BY season
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE sales (sale_id, product_id, sale_date, quantity, price)")
        db.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?)", [[1, 1, '2023-01-15', 5, 10.0], [2, 2, '2023-01-20', 4, 15.0], [3, 3, '2023-03-10', 3, 18.0], [4, 4, '2023-04-05', 1, 20.0], [5, 1, '2023-05-20', 2, 10.0], [6, 2, '2023-06-12', 4, 15.0], [7, 5, '2023-06-15', 5, 12.0], [8, 3, '2023-07-24', 2, 18.0], [9, 4, '2023-08-01', 5, 20.0], [10, 5, '2023-09-03', 3, 12.0], [11, 1, '2023-09-25', 6, 10.0], [12, 2, '2023-11-10', 4, 15.0], [13, 3, '2023-12-05', 6, 18.0], [14, 4, '2023-12-22', 3, 20.0], [15, 5, '2024-02-14', 2, 12.0]])
        db.execute("CREATE TABLE products (product_id, product_name, category)")
        db.executemany("INSERT INTO products VALUES (?, ?, ?)", [[1, 'Warm Jacket', 'Apparel'], [2, 'Designer Jeans', 'Apparel'], [3, 'Cutting Board', 'Kitchen'], [4, 'Smart Speaker', 'Tech'], [5, 'Yoga Mat', 'Fitness']])
        assert sorted(self.solve(db)) == [('Fall', 'Apparel', 10, 120.0), ('Spring', 'Kitchen', 3, 54.0), ('Summer', 'Tech', 5, 100.0), ('Winter', 'Apparel', 9, 110.0)]
        db.close()
