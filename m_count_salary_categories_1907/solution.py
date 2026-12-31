import sqlite3


class Solution:
    query = """
SELECT 'Low Salary' AS category, COUNT(*) AS accounts_count FROM Accounts WHERE income < 20000
UNION ALL SELECT 'Average Salary', COUNT(*) FROM Accounts WHERE income BETWEEN 20000 AND 50000
UNION ALL SELECT 'High Salary', COUNT(*) FROM Accounts WHERE income > 50000
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Accounts (account_id, income)")
        db.executemany("INSERT INTO Accounts VALUES (?, ?)", [[3, 108939], [2, 12747], [8, 87709], [6, 91796]])
        assert sorted(self.solve(db)) == [('Average Salary', 0), ('High Salary', 3), ('Low Salary', 1)]
        db.close()
