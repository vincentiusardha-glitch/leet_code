# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1259.Handshakes%20That%20Don%27t%20Cross
from functools import cache


class Solution:
    def numberOfWays(self, numPeople: int) -> int:
        @cache
        def dfs(i: int) -> int:
            if i < 2:
                return 1
            ans = 0
            for l in range(0, i, 2):
                r = i - l - 2
                ans += dfs(l) * dfs(r)
                ans %= mod
            return ans

        mod = 10**9 + 7
        return dfs(numPeople)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.numberOfWays(4) == 2
        assert self.numberOfWays(6) == 5
