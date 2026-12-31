# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3820.Pythagorean%20Distance%20Nodes%20in%20a%20Tree
from math import inf
from collections import deque


class Solution:
    def specialNodes(
        self, n: int, edges: list[list[int]], x: int, y: int, z: int
    ) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        def bfs(i: int) -> list[int]:
            q = deque([i])
            dist = [inf] * n
            dist[i] = 0
            while q:
                for _ in range(len(q)):
                    u = q.popleft()
                    for v in g[u]:
                        if dist[v] > dist[u] + 1:
                            dist[v] = dist[u] + 1
                            q.append(v)
            return dist

        d1 = bfs(x)
        d2 = bfs(y)
        d3 = bfs(z)
        ans = 0
        for a, b, c in zip(d1, d2, d3):
            s = a + b + c
            a, c = min(a, b, c), max(a, b, c)
            b = s - a - c
            if a * a + b * b == c * c:
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.specialNodes(4, [[0, 1], [0, 2], [0, 3]], 1, 2, 3) == 3
        assert self.specialNodes(4, [[0, 1], [1, 2], [2, 3]], 0, 3, 2) == 0
        assert self.specialNodes(4, [[0, 1], [1, 2], [1, 3]], 1, 3, 0) == 1
