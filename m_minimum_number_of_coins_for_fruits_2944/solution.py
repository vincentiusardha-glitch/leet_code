# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2944.Minimum%20Number%20of%20Coins%20for%20Fruits
from functools import cache


class Solution:
    def minimumCoins(self, prices: list[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i * 2 >= len(prices):
                return prices[i - 1]
            return prices[i - 1] + min(dfs(j) for j in range(i + 1, i * 2 + 2))

        return dfs(1)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minimumCoins([3, 1, 2]) == 4
        assert self.minimumCoins([1, 10, 1, 1]) == 2
        assert self.minimumCoins([26, 18, 6, 12, 49, 7, 45, 45]) == 39
