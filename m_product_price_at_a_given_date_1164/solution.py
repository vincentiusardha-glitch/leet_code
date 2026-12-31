import sqlite3


class Solution:
    query = """
WITH dates AS (
    SELECT product_id, MAX(CASE WHEN change_date <= '2019-08-16' THEN change_date END) AS last_day
    FROM Products GROUP BY product_id
)
SELECT d.product_id, COALESCE(p.new_price, 10) AS price
FROM dates d LEFT JOIN Products p ON d.product_id = p.product_id AND d.last_day = p.change_date
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Products (product_id, new_price, change_date)")
        db.executemany("INSERT INTO Products VALUES (?, ?, ?)", [[1, 20, '2019-08-14'], [2, 50, '2019-08-14'], [1, 30, '2019-08-15'], [1, 35, '2019-08-16'], [2, 65, '2019-08-17'], [3, 20, '2019-08-18']])
        assert sorted(self.solve(db)) == [(1, 35), (2, 50), (3, 10)]
        db.close()
