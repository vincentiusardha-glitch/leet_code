# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1690.Stone%20Game%20VII
from functools import cache
from itertools import accumulate


class Solution:
    def stoneGameVII(self, stones: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if i > j:
                return 0
            a = s[j + 1] - s[i + 1] - dfs(i + 1, j)
            b = s[j] - s[i] - dfs(i, j - 1)
            return max(a, b)

        s = list(accumulate(stones, initial=0))
        ans = dfs(0, len(stones) - 1)
        dfs.cache_clear()
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.stoneGameVII([5, 3, 1, 4, 2]) == 6
        assert self.stoneGameVII([7, 90, 5, 1, 100, 10, 10, 2]) == 122
