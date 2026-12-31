# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3290.Maximum%20Multiplication%20Score
from math import inf
from functools import cache


class Solution:
    def maxScore(self, a: list[int], b: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if j >= len(b):
                return 0 if i >= len(a) else -inf
            if i >= len(a):
                return 0
            return max(dfs(i, j + 1), a[i] * b[j] + dfs(i + 1, j + 1))

        return dfs(0, 0)

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.maxScore([3, 2, 5, 6], [2, -6, 4, -5, -3, 2, -7]) == 26
        assert self.maxScore([-1, 4, 5, -2], [-5, -1, -3, -2, -4]) == -1
