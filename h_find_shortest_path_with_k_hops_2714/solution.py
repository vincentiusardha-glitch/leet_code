# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2714.Find%20Shortest%20Path%20with%20K%20Hops
from math import inf
from heapq import heappop, heappush


class Solution:
    def shortestPathWithHops(
        self, n: int, edges: list[list[int]], s: int, d: int, k: int
    ) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        dist = [[inf] * (k + 1) for _ in range(n)]
        dist[s][0] = 0
        pq = [(0, s, 0)]
        while pq:
            dis, u, t = heappop(pq)
            for v, w in g[u]:
                if t + 1 <= k and dist[v][t + 1] > dis:
                    dist[v][t + 1] = dis
                    heappush(pq, (dis, v, t + 1))
                if dist[v][t] > dis + w:
                    dist[v][t] = dis + w
                    heappush(pq, (dis + w, v, t))
        return int(min(dist[d]))

    def run(self):
        # Time Complexity: O((n+m)*k* log (n*k))
        # Space Complexity: O(n*k+m)

        assert (
            self.shortestPathWithHops(4, [[0, 1, 4], [0, 2, 2], [2, 3, 6]], 1, 3, 2)
            == 2
        )
        assert (
            self.shortestPathWithHops(
                7,
                [
                    [3, 1, 9],
                    [3, 2, 4],
                    [4, 0, 9],
                    [0, 5, 6],
                    [3, 6, 2],
                    [6, 0, 4],
                    [1, 2, 4],
                ],
                4,
                1,
                2,
            )
            == 6
        )
        assert (
            self.shortestPathWithHops(
                5,
                [[0, 4, 2], [0, 1, 3], [0, 2, 1], [2, 1, 4], [1, 3, 4], [3, 4, 7]],
                2,
                3,
                1,
            )
            == 3
        )
