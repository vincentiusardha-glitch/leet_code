import sqlite3


class Solution:
    query = """
SELECT ROUND(AVG(CASE WHEN order_date = customer_pref_delivery_date THEN 100.0 ELSE 0.0 END), 2) AS immediate_percentage
FROM Delivery WHERE (customer_id, order_date) IN (
    SELECT customer_id, MIN(order_date) FROM Delivery GROUP BY customer_id
)
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Delivery (delivery_id, customer_id, order_date, customer_pref_delivery_date)")
        db.executemany("INSERT INTO Delivery VALUES (?, ?, ?, ?)", [[1, 1, '2019-08-01', '2019-08-02'], [2, 2, '2019-08-02', '2019-08-02'], [3, 1, '2019-08-11', '2019-08-12'], [4, 3, '2019-08-24', '2019-08-24'], [5, 3, '2019-08-21', '2019-08-22'], [6, 2, '2019-08-11', '2019-08-13'], [7, 4, '2019-08-09', '2019-08-09']])
        assert sorted(self.solve(db)) == [(50.0,)]
        db.close()
