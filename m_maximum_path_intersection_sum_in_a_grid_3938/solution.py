# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3938.Maximum%20Path%20Intersection%20Sum%20in%20a%20Grid
from math import inf


class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        # Opposite vertical directions force the intersection into one row or column.
        vertical = [0] * len(grid[0])
        best = -inf
        for i, row in enumerate(grid):
            horizontal = 0
            for j, x in enumerate(row):
                # A singleton needs two incoming and two outgoing edges.
                if 0 < i < len(grid) - 1 and 0 < j < len(row) - 1:
                    best = max(best, x)
                if i:
                    best = max(best, vertical[j] + x)
                if j:
                    best = max(best, horizontal + x)
                horizontal = max(0, horizontal) + x
                vertical[j] = max(0, vertical[j]) + x
        return best

    def run(self):
        # Time Complexity: O(m·n)
        # Space Complexity: O(n)

        assert self.maxScore([[1, 2, 0, -3], [1, -2, 1, 0], [-4, 2, -1, 3], [3, -3, 3, -2], [-1, -5, 0, 1]]) == 4
        assert self.maxScore([[4, -2, -3], [-1, -3, -1], [-4, 2, -1]]) == 3
