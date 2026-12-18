# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2920.Maximum%20Points%20After%20Collecting%20Coins%20From%20All%20Nodes
from functools import cache


class Solution:
    def maximumPoints(self, edges: list[list[int]], coins: list[int], k: int) -> int:
        @cache
        def dfs(i: int, fa: int, j: int) -> int:
            a = (coins[i] >> j) - k
            b = coins[i] >> (j + 1)
            for c in g[i]:
                if c != fa:
                    a += dfs(c, i, j)
                    if j < 14:
                        b += dfs(c, i, j + 1)
            return max(a, b)

        n = len(coins)
        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        ans = dfs(0, -1, 0)
        dfs.cache_clear()
        return ans

    def run(self):
        # Time Complexity: O(n* log V)
        # Space Complexity: O(n* log V)

        assert self.maximumPoints([[0, 1], [1, 2], [2, 3]], [10, 10, 3, 3], 5) == 11
        assert self.maximumPoints([[0, 1], [0, 2]], [8, 4, 4], 0) == 16
