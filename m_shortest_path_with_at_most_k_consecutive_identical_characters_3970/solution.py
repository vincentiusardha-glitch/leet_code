# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3970.Shortest%20Path%20With%20At%20Most%20K%20Consecutive%20Identical%20Characters
from math import inf
from heapq import heappop, heappush


class Solution:
    def shortestPath(self, n: int, edges: list[list[int]], labels: str, k: int) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))

        dist = [[inf] * (k + 1) for _ in range(n)]
        dist[0][1] = 0
        pq = [(0, 0, 1)]
        while pq:
            d, u, cur = heappop(pq)
            if u == n - 1:
                return d
            if d > dist[u][cur]:
                continue
            for v, w in g[u]:
                nxt = 1 if labels[v] != labels[u] else cur + 1
                nd = d + w
                if nxt <= k and nd < dist[v][nxt]:
                    dist[v][nxt] = nd
                    heappush(pq, (nd, v, nxt))
        return -1

    def run(self):
        # Time Complexity: O((n+m)·k·log(n·k))
        # Space Complexity: O((n+m)·k)

        assert self.shortestPath(3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], 'aab', 1) == 3
        assert self.shortestPath(3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], 'aab', 2) == 2
        assert self.shortestPath(3, [[0, 1, 1], [1, 2, 1]], 'aaa', 2) == -1
