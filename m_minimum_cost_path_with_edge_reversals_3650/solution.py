# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3650.Minimum%20Cost%20Path%20with%20Edge%20Reversals
from math import inf
from heapq import heappop, heappush


class Solution:
    def minCost(self, n: int, edges: list[list[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w * 2))
        pq = [(0, 0)]
        dist = [inf] * n
        dist[0] = 0
        while pq:
            d, u = heappop(pq)
            if d > dist[u]:
                continue
            if u == n - 1:
                return d
            for v, w in g[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
        return -1

    def run(self):
        # Time Complexity: O(n+mlog(m))
        # Space Complexity: O(n+m)

        assert self.minCost(4, [[0, 1, 3], [3, 1, 1], [2, 3, 4], [0, 2, 2]]) == 5
        assert self.minCost(4, [[0, 2, 1], [2, 1, 1], [1, 3, 1], [2, 3, 3]]) == 3
