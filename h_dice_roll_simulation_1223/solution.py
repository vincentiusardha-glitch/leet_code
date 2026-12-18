# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1223.Dice%20Roll%20Simulation
from functools import cache


class Solution:
    def dieSimulator(self, n: int, rollMax: list[int]) -> int:
        @cache
        def dfs(i, j, x):
            if i >= n:
                return 1
            ans = 0
            for k in range(1, 7):
                if k != j:
                    ans += dfs(i + 1, k, 1)
                elif x < rollMax[j - 1]:
                    ans += dfs(i + 1, j, x + 1)
            return ans % (10**9 + 7)

        return dfs(0, 0, 0)

    def run(self):
        # Time Complexity: O(n*r)
        # Space Complexity: O(n*r)

        assert self.dieSimulator(2, [1, 1, 2, 2, 2, 3]) == 34
        assert self.dieSimulator(2, [1, 1, 1, 1, 1, 1]) == 30
        assert self.dieSimulator(3, [1, 1, 1, 2, 2, 3]) == 181
