import sqlite3


class Solution:
    query = """
SELECT transaction_date,
       SUM(CASE WHEN amount % 2 <> 0 THEN amount ELSE 0 END) AS odd_sum,
       SUM(CASE WHEN amount % 2 = 0 THEN amount ELSE 0 END) AS even_sum
FROM transactions GROUP BY transaction_date ORDER BY transaction_date
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE transactions (transaction_id, amount, transaction_date)")
        db.executemany("INSERT INTO transactions VALUES (?, ?, ?)", [[1, 150, '2024-07-01'], [2, 200, '2024-07-01'], [3, 75, '2024-07-01'], [4, 300, '2024-07-02'], [5, 50, '2024-07-02'], [6, 120, '2024-07-03']])
        assert sorted(self.solve(db)) == [('2024-07-01', 75, 350), ('2024-07-02', 0, 350), ('2024-07-03', 0, 120)]
        db.close()
