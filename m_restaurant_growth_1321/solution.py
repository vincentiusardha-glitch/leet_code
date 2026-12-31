import sqlite3


class Solution:
    query = """
WITH daily AS (
    SELECT visited_on, SUM(amount) AS total FROM Customer GROUP BY visited_on
), weekly AS (
    SELECT visited_on, SUM(total) OVER (ORDER BY visited_on ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS amount,
           ROW_NUMBER() OVER (ORDER BY visited_on) AS day_num FROM daily
)
SELECT visited_on, amount, ROUND(amount / 7.0, 2) AS average_amount
FROM weekly WHERE day_num >= 7 ORDER BY visited_on
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Customer (customer_id, name, visited_on, amount)")
        db.executemany("INSERT INTO Customer VALUES (?, ?, ?, ?)", [[1, 'Jhon', '2019-01-01', 100], [2, 'Daniel', '2019-01-02', 110], [3, 'Jade', '2019-01-03', 120], [4, 'Khaled', '2019-01-04', 130], [5, 'Winston', '2019-01-05', 110], [6, 'Elvis', '2019-01-06', 140], [7, 'Anna', '2019-01-07', 150], [8, 'Maria', '2019-01-08', 80], [9, 'Jaze', '2019-01-09', 110], [1, 'Jhon', '2019-01-10', 130], [3, 'Jade', '2019-01-10', 150]])
        assert sorted(self.solve(db)) == [('2019-01-07', 860, 122.86), ('2019-01-08', 840, 120), ('2019-01-09', 840, 120), ('2019-01-10', 1000, 142.86)]
        db.close()
