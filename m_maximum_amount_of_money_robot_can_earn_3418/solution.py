# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3418.Maximum%20Amount%20of%20Money%20Robot%20Can%20Earn
from math import inf
from functools import cache


class Solution:
    def maximumAmount(self, coins: list[list[int]]) -> int:
        @cache
        def dfs(i: int, j: int, k: int) -> int:
            if i >= m or j >= n:
                return -inf
            if i == m - 1 and j == n - 1:
                return max(coins[i][j], 0) if k else coins[i][j]
            ans = coins[i][j] + max(dfs(i + 1, j, k), dfs(i, j + 1, k))
            if coins[i][j] < 0 and k:
                ans = max(ans, dfs(i + 1, j, k - 1), dfs(i, j + 1, k - 1))
            return ans

        m, n = len(coins), len(coins[0])
        ans = dfs(0, 0, 2)
        dfs.cache_clear()
        return ans

    def run(self):
        # Time Complexity: O(mnk)
        # Space Complexity: O(mnk)

        assert self.maximumAmount([[0, 1, -1], [1, -2, 3], [2, -3, 4]]) == 8
        assert self.maximumAmount([[10, 10, 10], [10, 10, 10]]) == 40
