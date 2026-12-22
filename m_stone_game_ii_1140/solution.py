# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1140.Stone%20Game%20II
from functools import cache
from itertools import accumulate


class Solution:
    def stoneGameII(self, piles: list[int]) -> int:
        @cache
        def dfs(i, m):
            if m * 2 >= n - i:
                return s[n] - s[i]
            return max(
                s[n] - s[i] - dfs(i + x, max(m, x)) for x in range(1, m << 1 | 1)
            )

        n = len(piles)
        s = list(accumulate(piles, initial=0))
        return dfs(0, 1)

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.stoneGameII([2, 7, 9, 4, 4]) == 10
        assert self.stoneGameII([1, 2, 3, 4, 5, 100]) == 104
