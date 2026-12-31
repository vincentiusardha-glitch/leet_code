# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3742.Maximum%20Path%20Score%20in%20a%20Grid
from math import inf
from functools import cache


class Solution:
    def maxPathScore(self, grid: list[list[int]], k: int) -> int:
        @cache
        def dfs(i: int, j: int, k: int) -> int:
            if i < 0 or j < 0 or k < 0:
                return -inf
            if i == 0 and j == 0:
                return 0
            res = grid[i][j]
            if grid[i][j]:
                k -= 1
            a = dfs(i - 1, j, k)
            b = dfs(i, j - 1, k)
            res += max(a, b)
            return res

        ans = dfs(len(grid) - 1, len(grid[0]) - 1, k)
        dfs.cache_clear()
        return -1 if ans < 0 else ans

    def run(self):
        # Time Complexity: O(mnk)
        # Space Complexity: O(mnk)

        assert self.maxPathScore([[0, 1], [2, 0]], 1) == 2
        assert self.maxPathScore([[0, 1], [1, 2]], 1) == -1
