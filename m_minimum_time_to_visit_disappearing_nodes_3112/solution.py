# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3112.Minimum%20Time%20to%20Visit%20Disappearing%20Nodes
from math import inf
from collections import defaultdict
from heapq import heappop, heappush


class Solution:
    def minimumTime(
        self, n: int, edges: list[list[int]], disappear: list[int]
    ) -> list[int]:
        g = defaultdict(list)
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        dist = [inf] * n
        dist[0] = 0
        pq = [(0, 0)]
        while pq:
            du, u = heappop(pq)
            if du > dist[u]:
                continue
            for v, w in g[u]:
                if dist[v] > dist[u] + w and dist[u] + w < disappear[v]:
                    dist[v] = dist[u] + w
                    heappush(pq, (dist[v], v))
        return [a if a < b else -1 for a, b in zip(dist, disappear)]

    def run(self):
        # Time Complexity: O(mlog(m))
        # Space Complexity: O(m)

        assert self.minimumTime(3, [[0, 1, 2], [1, 2, 1], [0, 2, 4]], [1, 1, 5]) == [0, -1, 4]
        assert self.minimumTime(3, [[0, 1, 2], [1, 2, 1], [0, 2, 4]], [1, 3, 5]) == [0, 2, 3]
        assert self.minimumTime(2, [[0, 1, 1]], [1, 1]) == [0, -1]
