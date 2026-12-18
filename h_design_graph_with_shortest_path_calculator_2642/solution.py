# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2642.Design%20Graph%20With%20Shortest%20Path%20Calculator
from math import inf


class Graph:
    def __init__(self, n: int, edges: list[list[int]]):
        self.n = n
        self.g = [[inf] * n for _ in range(n)]
        for f, t, c in edges:
            self.g[f][t] = c

    def addEdge(self, edge: list[int]) -> None:
        f, t, c = edge
        self.g[f][t] = c

    def shortestPath(self, node1: int, node2: int) -> int:
        dist = [inf] * self.n
        dist[node1] = 0
        vis = [False] * self.n
        for _ in range(self.n):
            t = -1
            for j in range(self.n):
                if not vis[j] and (t == -1 or dist[t] > dist[j]):
                    t = j
            vis[t] = True
            for j in range(self.n):
                dist[j] = min(dist[j], dist[t] + self.g[t][j])
        return -1 if dist[node2] == inf else dist[node2]


class Solution:

    def run(self):
        # Time Complexity: O((q+1)*n^2)
        # Space Complexity: O(n^2)

        obj = Graph(4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]])
        assert obj.shortestPath(3, 2) == 6
        assert obj.shortestPath(0, 3) == -1
        obj.addEdge([1, 3, 4])
        assert obj.shortestPath(0, 3) == 6

        obj = Graph(2, [[0, 1, 5]])
        assert obj.shortestPath(1, 0) == -1
