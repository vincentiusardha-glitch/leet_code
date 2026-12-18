# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1553.Minimum%20Number%20of%20Days%20to%20Eat%20N%20Oranges
from functools import cache


class Solution:
    def minDays(self, n: int) -> int:
        @cache
        def dfs(n: int) -> int:
            if n < 2:
                return n
            return 1 + min(n % 2 + dfs(n // 2), n % 3 + dfs(n // 3))

        return dfs(n)

    def run(self):
        # Time Complexity: O(log ^2(n))
        # Space Complexity: O(log ^2(n))

        assert self.minDays(10) == 4
        assert self.minDays(6) == 3
