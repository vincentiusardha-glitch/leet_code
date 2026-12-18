# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2203.Minimum%20Weighted%20Subgraph%20With%20the%20Required%20Paths
from math import inf
from collections import defaultdict
from heapq import heappop, heappush


class Solution:
    def minimumWeight(
        self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int
    ) -> int:
        def dijkstra(g, u):
            dist = [inf] * n
            dist[u] = 0
            q = [(0, u)]
            while q:
                d, u = heappop(q)
                if d > dist[u]:
                    continue
                for v, w in g[u]:
                    if dist[v] > dist[u] + w:
                        dist[v] = dist[u] + w
                        heappush(q, (dist[v], v))
            return dist

        g = defaultdict(list)
        rg = defaultdict(list)
        for f, t, w in edges:
            g[f].append((t, w))
            rg[t].append((f, w))
        d1 = dijkstra(g, src1)
        d2 = dijkstra(g, src2)
        d3 = dijkstra(rg, dest)
        ans = min(sum(v) for v in zip(d1, d2, d3))
        return -1 if ans >= inf else ans

    def run(self):
        # Time Complexity: O((n+m)* log n)
        # Space Complexity: O(n+m)

        assert (
            self.minimumWeight(
                6,
                [
                    [0, 2, 2],
                    [0, 5, 6],
                    [1, 0, 3],
                    [1, 4, 5],
                    [2, 1, 1],
                    [2, 3, 3],
                    [2, 3, 4],
                    [3, 4, 2],
                    [4, 5, 1],
                ],
                0,
                1,
                5,
            )
            == 9
        )
        assert self.minimumWeight(3, [[0, 1, 1], [2, 1, 1]], 0, 1, 2) == -1
