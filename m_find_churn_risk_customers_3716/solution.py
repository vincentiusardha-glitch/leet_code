import sqlite3
from datetime import date


class Solution:
    query = """
WITH plans AS (
    SELECT user_id, plan_name, monthly_amount, event_type,
           MAX(monthly_amount) OVER w AS highest,
           DATEDIFF(event_date, MIN(event_date) OVER w) AS days_active,
           SUM(event_type = 'downgrade') OVER w AS downgrades,
           ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_date DESC, event_id DESC) AS rn
    FROM subscription_events WINDOW w AS (PARTITION BY user_id)
)
SELECT user_id, plan_name AS current_plan, monthly_amount AS current_monthly_amount,
       highest AS max_historical_amount, days_active AS days_as_subscriber
FROM plans WHERE rn = 1 AND event_type <> 'cancel' AND downgrades > 0
    AND monthly_amount * 2 < highest AND days_active >= 60
ORDER BY days_as_subscriber DESC, user_id
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.create_function("DATEDIFF", 2, lambda a, b: (date.fromisoformat(a) - date.fromisoformat(b)).days)
        db.execute("CREATE TABLE subscription_events (event_id, user_id, event_date, event_type, plan_name, monthly_amount)")
        db.executemany("INSERT INTO subscription_events VALUES (?, ?, ?, ?, ?, ?)", [[1, 501, '2024-01-01', 'start', 'premium', 29.99], [2, 501, '2024-02-15', 'downgrade', 'standard', 19.99], [3, 501, '2024-03-20', 'downgrade', 'basic', 9.99], [4, 502, '2024-01-05', 'start', 'standard', 19.99], [5, 502, '2024-02-10', 'upgrade', 'premium', 29.99], [6, 502, '2024-03-15', 'downgrade', 'basic', 9.99], [7, 503, '2024-01-10', 'start', 'basic', 9.99], [8, 503, '2024-02-20', 'upgrade', 'standard', 19.99], [9, 503, '2024-03-25', 'upgrade', 'premium', 29.99], [10, 504, '2024-01-15', 'start', 'premium', 29.99], [11, 504, '2024-03-01', 'downgrade', 'standard', 19.99], [12, 504, '2024-03-30', 'cancel', None, 0.0], [13, 505, '2024-02-01', 'start', 'basic', 9.99], [14, 505, '2024-02-28', 'upgrade', 'standard', 19.99], [15, 506, '2024-01-20', 'start', 'premium', 29.99], [16, 506, '2024-03-10', 'downgrade', 'basic', 9.99]])
        assert sorted(self.solve(db)) == [(501, 'basic', 9.99, 29.99, 79), (502, 'basic', 9.99, 29.99, 70)]
        db.close()
