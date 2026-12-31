import sqlite3


class Solution:
    query = """
SELECT u.user_id AS buyer_id, u.join_date, COUNT(o.order_id) AS orders_in_2019
FROM Users u LEFT JOIN Orders o ON u.user_id = o.buyer_id
AND o.order_date >= '2019-01-01' AND o.order_date < '2020-01-01'
GROUP BY u.user_id, u.join_date
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Users (user_id, join_date, favorite_brand)")
        db.executemany("INSERT INTO Users VALUES (?, ?, ?)", [[1, '2018-01-01', 'Lenovo'], [2, '2018-02-09', 'Samsung'], [3, '2018-01-19', 'LG'], [4, '2018-05-21', 'HP']])
        db.execute("CREATE TABLE Orders (order_id, order_date, item_id, buyer_id, seller_id)")
        db.executemany("INSERT INTO Orders VALUES (?, ?, ?, ?, ?)", [[1, '2019-08-01', 4, 1, 2], [2, '2018-08-02', 2, 1, 3], [3, '2019-08-03', 3, 2, 3], [4, '2018-08-04', 1, 4, 2], [5, '2018-08-04', 1, 3, 4], [6, '2019-08-05', 2, 2, 4]])
        db.execute("CREATE TABLE Items (item_id, item_brand)")
        db.executemany("INSERT INTO Items VALUES (?, ?)", [[1, 'Samsung'], [2, 'Lenovo'], [3, 'LG'], [4, 'HP']])
        assert sorted(self.solve(db)) == [(1, '2018-01-01', 1), (2, '2018-02-09', 2), (3, '2018-01-19', 0), (4, '2018-05-21', 0)]
        db.close()
