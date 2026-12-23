# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1975.Maximum%20Matrix%20Sum
from math import inf


class Solution:
    def maxMatrixSum(self, matrix: list[list[int]]) -> int:
        mi = inf
        s = cnt = 0
        for row in matrix:
            for x in row:
                cnt += x < 0
                y = abs(x)
                mi = min(mi, y)
                s += y
        return s if cnt % 2 == 0 else s - mi * 2

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.maxMatrixSum([[1, -1], [-1, 1]]) == 4
        assert self.maxMatrixSum([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]) == 16
