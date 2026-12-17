# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1872.Stone%20Game%20VIII
from functools import cache
from itertools import accumulate


class Solution:
    def stoneGameVIII(self, stones: list[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(stones) - 1:
                return s[-1]
            return max(dfs(i + 1), s[i] - dfs(i + 1))

        s = list(accumulate(stones))
        return dfs(1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.stoneGameVIII([-1, 2, -3, 4, -5]) == 5
        assert self.stoneGameVIII([7, -6, 5, 10, 5, -2, -6]) == 13
        assert self.stoneGameVIII([-10, -12]) == -22
