class Solution:
    def maxVacationDays(self, flights: list[list[int]], days: list[list[int]]) -> int:
        n = len(days)
        best = [0] * n
        for week in reversed(range(len(days[0]))):
            future = [best[j] + days[j][week] for j in range(n)]
            best = [
                max(future[j] for j in range(n) if i == j or flights[i][j])
                for i in range(n)
            ]
        return best[0]

    def run(self):
        # Time Complexity: O(weeks * cities^2)
        # Space Complexity: O(cities)

        assert self.maxVacationDays([[0, 1], [1, 0]], [[1, 6], [7, 1]]) == 13
        assert self.maxVacationDays([[0, 0], [0, 0]], [[1], [7]]) == 1
        assert self.maxVacationDays([[0]], [[2, 3, 4]]) == 9
