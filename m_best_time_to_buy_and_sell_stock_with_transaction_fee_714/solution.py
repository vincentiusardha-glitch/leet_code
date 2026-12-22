# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0714.Best%20Time%20to%20Buy%20and%20Sell%20Stock%20with%20Transaction%20Fee
from functools import cache


class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if i >= len(prices):
                return 0
            ans = dfs(i + 1, j)
            if j:
                ans = max(ans, prices[i] + dfs(i + 1, 0) - fee)
            else:
                ans = max(ans, -prices[i] + dfs(i + 1, 1))
            return ans

        return dfs(0, 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxProfit([1, 3, 2, 8, 4, 9], 2) == 8
        assert self.maxProfit([1, 3, 7, 5, 10, 3], 3) == 6
