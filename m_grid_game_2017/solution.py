# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2017.Grid%20Game
from math import inf


class Solution:
    def gridGame(self, grid: list[list[int]]) -> int:
        ans = inf
        s1, s2 = sum(grid[0]), 0
        for j, v in enumerate(grid[0]):
            s1 -= v
            ans = min(ans, max(s1, s2))
            s2 += grid[1][j]
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.gridGame([[2, 5, 4], [1, 5, 1]]) == 4
        assert self.gridGame([[3, 3, 1], [8, 5, 2]]) == 4
        assert self.gridGame([[1, 3, 1, 15], [1, 3, 3, 1]]) == 7
