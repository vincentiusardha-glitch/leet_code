# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2403.Minimum%20Time%20to%20Kill%20All%20Monsters
from math import inf
from functools import cache


class Solution:
    def minimumTime(self, power: list[int]) -> int:
        @cache
        def dfs(mask: int) -> int:
            if mask == 0:
                return 0
            ans = inf
            gain = 1 + (n - mask.bit_count())
            for i, x in enumerate(power):
                if mask >> i & 1:
                    ans = min(ans, dfs(mask ^ (1 << i)) + (x + gain - 1) // gain)
            return ans

        n = len(power)
        return dfs((1 << n) - 1)

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(2^n)

        assert self.minimumTime([3, 1, 4]) == 4
        assert self.minimumTime([1, 1, 4]) == 4
        assert self.minimumTime([1, 2, 4, 9]) == 6
