# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3604.Minimum%20Time%20to%20Reach%20Destination%20in%20Directed%20Graph
from math import inf
from heapq import heappop, heappush


class Solution:
    def minTime(self, n: int, edges: list[list[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v, start, end in edges:
            g[u].append((v, start, end))
        dist = [inf] * n
        dist[0] = 0
        q = [(0, 0)]
        while q:
            time, u = heappop(q)
            if u == n - 1:
                return time
            if time != dist[u]:
                continue
            for v, start, end in g[u]:
                arrival = max(time, start) + 1
                if time <= end and arrival < dist[v]:
                    dist[v] = arrival
                    heappush(q, (arrival, v))
        return -1

    def run(self):
        # Time Complexity: O((V+E)*log(E+2))
        # Space Complexity: O(V+E)

        assert self.minTime(3, [[0, 1, 0, 1], [1, 2, 2, 5]]) == 3
        assert self.minTime(4, [[0, 1, 0, 3], [1, 3, 7, 8], [0, 2, 1, 5], [2, 3, 4, 7]]) == 5
        assert self.minTime(3, [[1, 0, 1, 3], [1, 2, 3, 5]]) == -1
