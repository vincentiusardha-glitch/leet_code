# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1575.Count%20All%20Possible%20Routes
from functools import cache


class Solution:
    def countRoutes(
        self, locations: list[int], start: int, finish: int, fuel: int
    ) -> int:
        @cache
        def dfs(i: int, k: int) -> int:
            if k < abs(locations[i] - locations[finish]):
                return 0
            ans = int(i == finish)
            for j, x in enumerate(locations):
                if j != i:
                    ans = (ans + dfs(j, k - abs(locations[i] - x))) % mod
            return ans

        mod = 10**9 + 7
        return dfs(start, fuel)

    def run(self):
        # Time Complexity: O(f*n^2)
        # Space Complexity: O(f*n)

        assert self.countRoutes([2, 3, 6, 8, 4], 1, 3, 5) == 4
        assert self.countRoutes([4, 3, 1], 1, 0, 6) == 5
        assert self.countRoutes([5, 2, 1], 0, 2, 3) == 0
