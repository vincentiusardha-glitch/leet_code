import sqlite3


class Solution:
    query = """
WITH efficiency AS (
    SELECT driver_id,
           AVG(CASE WHEN SUBSTR(trip_date, 6, 2) <= '06' THEN 1.0 * distance_km / fuel_consumed END) AS a,
           AVG(CASE WHEN SUBSTR(trip_date, 6, 2) > '06' THEN 1.0 * distance_km / fuel_consumed END) AS b
    FROM trips GROUP BY driver_id
)
SELECT driver_id, driver_name, ROUND(a, 2) AS first_half_avg, ROUND(b, 2) AS second_half_avg,
       ROUND(b - a, 2) AS efficiency_improvement
FROM drivers JOIN efficiency USING (driver_id) WHERE b > a ORDER BY efficiency_improvement DESC, driver_name
"""

    def solve(self, db: sqlite3.Connection) -> list[tuple]:
        return db.execute(self.query).fetchall()

    def run(self) -> None:
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE drivers (driver_id, driver_name)")
        db.executemany("INSERT INTO drivers VALUES (?, ?)", [[1, 'Alice Johnson'], [2, 'Bob Smith'], [3, 'Carol Davis'], [4, 'David Wilson'], [5, 'Emma Brown']])
        db.execute("CREATE TABLE trips (trip_id, driver_id, trip_date, distance_km, fuel_consumed)")
        db.executemany("INSERT INTO trips VALUES (?, ?, ?, ?, ?)", [[1, 1, '2023-02-15', 120.5, 10.2], [2, 1, '2023-03-20', 200.0, 16.5], [3, 1, '2023-08-10', 150.0, 11.0], [4, 1, '2023-09-25', 180.0, 12.5], [5, 2, '2023-01-10', 100.0, 9.0], [6, 2, '2023-04-15', 250.0, 22.0], [7, 2, '2023-10-05', 200.0, 15.0], [8, 3, '2023-03-12', 80.0, 8.5], [9, 3, '2023-05-18', 90.0, 9.2], [10, 4, '2023-07-22', 160.0, 12.8], [11, 4, '2023-11-30', 140.0, 11.0], [12, 5, '2023-02-28', 110.0, 11.5]])
        assert sorted(self.solve(db)) == [(1, 'Alice Johnson', 11.97, 14.02, 2.05), (2, 'Bob Smith', 11.24, 13.33, 2.1)]
        db.close()
