# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0837.New%2021%20Game
from functools import cache


class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        @cache
        def dfs(i: int) -> float:
            if i >= k:
                return int(i <= n)
            if i == k - 1:
                return min(n - k + 1, maxPts) / maxPts
            return dfs(i + 1) + (dfs(i + 1) - dfs(i + maxPts + 1)) / maxPts

        return dfs(0)

    def run(self):
        # Time Complexity: O(k+maxPts)
        # Space Complexity: O(k)

        assert abs(self.new21Game(10, 1, 10) - 1.0) < 1e-5
        assert abs(self.new21Game(6, 1, 10) - 0.6) < 1e-5
        assert abs(self.new21Game(21, 17, 10) - 0.73278) < 1e-5
