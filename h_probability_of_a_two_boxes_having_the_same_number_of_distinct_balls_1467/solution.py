# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1467.Probability%20of%20a%20Two%20Boxes%20Having%20The%20Same%20Number%20of%20Distinct%20Balls
from math import comb
from functools import cache


class Solution:
    def getProbability(self, balls: list[int]) -> float:
        @cache
        def dfs(i: int, j: int, diff: int) -> float:
            if i >= k:
                return 1 if j == 0 and diff == 0 else 0
            if j < 0:
                return 0
            ans = 0
            for x in range(balls[i] + 1):
                y = 1 if x == balls[i] else (-1 if x == 0 else 0)
                ans += dfs(i + 1, j - x, diff + y) * comb(balls[i], x)
            return ans

        n = sum(balls) >> 1
        k = len(balls)
        return dfs(0, n, 0) / comb(n << 1, n)

    def run(self):
        # Time Complexity: O(7^n)
        # Space Complexity: O(n)

        assert abs(self.getProbability([1, 1]) - 1.0) < 1e-5
        assert abs(self.getProbability([2, 1, 1]) - 0.66667) < 1e-5
        assert abs(self.getProbability([1, 2, 1, 2]) - 0.6) < 1e-5
