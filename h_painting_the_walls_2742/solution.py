# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2742.Painting%20the%20Walls
from math import inf
from functools import cache


class Solution:
    def paintWalls(self, cost: list[int], time: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if n - i <= j:
                return 0
            if i >= n:
                return inf
            return min(dfs(i + 1, j + time[i]) + cost[i], dfs(i + 1, j - 1))

        n = len(cost)
        return dfs(0, 0)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.paintWalls([1, 2, 3, 2], [1, 2, 3, 2]) == 3
        assert self.paintWalls([2, 3, 4, 2], [1, 1, 1, 1]) == 4
