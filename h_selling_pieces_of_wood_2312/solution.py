# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2312.Selling%20Pieces%20of%20Wood
from collections import defaultdict
from functools import cache


class Solution:
    def sellingWood(self, m: int, n: int, prices: list[list[int]]) -> int:
        @cache
        def dfs(h: int, w: int) -> int:
            ans = d[h].get(w, 0)
            for i in range(1, h // 2 + 1):
                ans = max(ans, dfs(i, w) + dfs(h - i, w))
            for i in range(1, w // 2 + 1):
                ans = max(ans, dfs(h, i) + dfs(h, w - i))
            return ans

        d = defaultdict(dict)
        for h, w, p in prices:
            d[h][w] = p
        return dfs(m, n)

    def run(self):
        # Time Complexity: O(m*n*(m+n))
        # Space Complexity: O(m*n)

        assert self.sellingWood(3, 5, [[1, 4, 2], [2, 2, 7], [2, 1, 3]]) == 19
        assert self.sellingWood(4, 6, [[3, 2, 10], [1, 4, 2], [4, 1, 3]]) == 32
