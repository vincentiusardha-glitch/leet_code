# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2646.Minimize%20the%20Total%20Price%20of%20the%20Trips
from collections import Counter


class Solution:
    def minimumTotalPrice(
        self, n: int, edges: list[list[int]], price: list[int], trips: list[list[int]]
    ) -> int:
        def dfs(i: int, fa: int, k: int) -> bool:
            cnt[i] += 1
            if i == k:
                return True
            ok = any(j != fa and dfs(j, i, k) for j in g[i])
            if not ok:
                cnt[i] -= 1
            return ok

        def dfs2(i: int, fa: int) -> (int, int):
            a = cnt[i] * price[i]
            b = a // 2
            for j in g[i]:
                if j != fa:
                    x, y = dfs2(j, i)
                    a += min(x, y)
                    b += x
            return a, b

        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        cnt = Counter()
        for start, end in trips:
            dfs(start, -1, end)
        return min(dfs2(0, -1))

    def run(self):
        # Time Complexity: O(n*q)
        # Space Complexity: O(n)

        assert (
            self.minimumTotalPrice(
                4, [[0, 1], [1, 2], [1, 3]], [2, 2, 10, 6], [[0, 3], [2, 1], [2, 3]]
            )
            == 23
        )
        assert self.minimumTotalPrice(2, [[0, 1]], [2, 2], [[0, 0]]) == 1
