# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3195.Find%20the%20Minimum%20Area%20to%20Cover%20All%20Ones%20I
from math import inf


class Solution:
    def minimumArea(self, grid: list[list[int]]) -> int:
        x1 = y1 = inf
        x2 = y2 = -inf
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x == 1:
                    x1 = min(x1, i)
                    y1 = min(y1, j)
                    x2 = max(x2, i)
                    y2 = max(y2, j)
        return (x2 - x1 + 1) * (y2 - y1 + 1)

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.minimumArea([[0, 1, 0], [1, 0, 1]]) == 6
        assert self.minimumArea([[1, 0], [0, 0]]) == 1
