import sqlite3


class Solution:
    query = """
SELECT SUBSTR(trans_date, 1, 7) AS month, country, COUNT(*) AS trans_count,
       SUM(CASE WHEN state = 'approved' THEN 1 ELSE 0 END) AS approved_count,
       SUM(amount) AS trans_total_amount,
       SUM(CASE WHEN state = 'approved' THEN amount ELSE 0 END) AS approved_total_amount
FROM Transactions GROUP BY SUBSTR(trans_date, 1, 7), country
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Transactions (id, country, state, amount, trans_date)")
        db.executemany("INSERT INTO Transactions VALUES (?, ?, ?, ?, ?)", [[121, 'US', 'approved', 1000, '2018-12-18'], [122, 'US', 'declined', 2000, '2018-12-19'], [123, 'US', 'approved', 2000, '2019-01-01'], [124, 'DE', 'approved', 2000, '2019-01-07']])
        assert sorted(self.solve(db)) == [('2018-12', 'US', 2, 1, 3000, 1000), ('2019-01', 'DE', 1, 1, 2000, 2000), ('2019-01', 'US', 1, 1, 2000, 2000)]
        db.close()
