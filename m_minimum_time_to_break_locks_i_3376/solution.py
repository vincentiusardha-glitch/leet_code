# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3376.Minimum%20Time%20to%20Break%20Locks%20I
from math import inf
from functools import cache


class Solution:
    def findMinimumTime(self, strength: list[int], K: int) -> int:
        @cache
        def dfs(i: int) -> int:
            if i == (1 << len(strength)) - 1:
                return 0
            cnt = i.bit_count()
            x = 1 + cnt * K
            ans = inf
            for j, s in enumerate(strength):
                if i >> j & 1 ^ 1:
                    ans = min(ans, dfs(i | 1 << j) + (s + x - 1) // x)
            return ans

        return dfs(0)

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(2^n)

        assert self.findMinimumTime([3, 4, 1], 1) == 4
        assert self.findMinimumTime([2, 5, 4], 2) == 5
