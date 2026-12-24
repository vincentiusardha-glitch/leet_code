# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2466.Count%20Ways%20To%20Build%20Good%20Strings
from functools import cache


class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        @cache
        def dfs(i):
            if i > high:
                return 0
            ans = 0
            if low <= i <= high:
                ans += 1
            ans += dfs(i + zero) + dfs(i + one)
            return ans % mod

        mod = 10**9 + 7
        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countGoodStrings(3, 3, 1, 1) == 8
        assert self.countGoodStrings(2, 3, 1, 2) == 5
