import sqlite3


class Solution:
    query = """
WITH stats AS (
    SELECT customer_id, order_rating,
           CASE WHEN SUBSTR(order_timestamp, 12, 8) BETWEEN '11:00:00' AND '14:00:00'
                  OR SUBSTR(order_timestamp, 12, 8) BETWEEN '18:00:00' AND '21:00:00' THEN 1 ELSE 0 END AS peak
    FROM restaurant_orders
)
SELECT customer_id, COUNT(*) AS total_orders, ROUND(100.0 * SUM(peak) / COUNT(*), 0) AS peak_hour_percentage,
       ROUND(AVG(order_rating), 2) AS average_rating
FROM stats GROUP BY customer_id
HAVING COUNT(*) >= 3 AND 5 * SUM(peak) >= 3 * COUNT(*) AND AVG(order_rating) >= 4
    AND 2 * COUNT(order_rating) >= COUNT(*)
ORDER BY average_rating DESC, customer_id DESC
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE restaurant_orders (order_id, customer_id, order_timestamp, order_amount, payment_method, order_rating)")
        db.executemany("INSERT INTO restaurant_orders VALUES (?, ?, ?, ?, ?, ?)", [[1, 101, '2024-03-01 12:30:00', 25.5, 'card', 5], [2, 101, '2024-03-02 19:15:00', 32.0, 'app', 4], [3, 101, '2024-03-03 13:45:00', 28.75, 'card', 5], [4, 101, '2024-03-04 20:30:00', 41.0, 'app', None], [5, 102, '2024-03-01 11:30:00', 18.5, 'cash', 4], [6, 102, '2024-03-02 12:00:00', 22.0, 'card', 3], [7, 102, '2024-03-03 15:30:00', 19.75, 'cash', None], [8, 103, '2024-03-01 19:00:00', 55.0, 'app', 5], [9, 103, '2024-03-02 20:45:00', 48.5, 'app', 4], [10, 103, '2024-03-03 18:30:00', 62.0, 'card', 5], [11, 104, '2024-03-01 10:00:00', 15.0, 'cash', 3], [12, 104, '2024-03-02 09:30:00', 18.0, 'cash', 2], [13, 104, '2024-03-03 16:00:00', 20.0, 'card', 3], [14, 105, '2024-03-01 12:15:00', 30.0, 'app', 4], [15, 105, '2024-03-02 13:00:00', 35.5, 'app', 5], [16, 105, '2024-03-03 11:45:00', 28.0, 'card', 4]])
        assert sorted(self.solve(db)) == [(101, 4, 100, 4.67), (103, 3, 100, 4.67), (105, 3, 100, 4.33)]
        db.execute("DELETE FROM restaurant_orders")
        db.executemany("INSERT INTO restaurant_orders (customer_id, order_timestamp, order_rating) VALUES (106, ?, ?)", [("2024-01-01 12:00:00", 4), ("2024-01-02 19:00:00", 5), ("2024-01-03 09:00:00", None)])
        assert self.solve(db) == [(106, 3, 67, 4.5)]
        db.close()
