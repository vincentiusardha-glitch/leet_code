# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2608.Shortest%20Cycle%20in%20a%20Graph
from math import inf
from collections import defaultdict, deque


class Solution:
    def findShortestCycle(self, n: int, edges: list[list[int]]) -> int:
        def bfs(u: int, v: int) -> int:
            dist = [inf] * n
            dist[u] = 0
            q = deque([u])
            while q:
                i = q.popleft()
                for j in g[i]:
                    if (i, j) != (u, v) and (j, i) != (u, v) and dist[j] == inf:
                        dist[j] = dist[i] + 1
                        q.append(j)
            return dist[v] + 1

        g = defaultdict(set)
        for u, v in edges:
            g[u].add(v)
            g[v].add(u)
        ans = min(bfs(u, v) for u, v in edges)
        return ans if ans < inf else -1

    def run(self):
        # Time Complexity: O(n*(n+m))
        # Space Complexity: O(n+m)

        assert (
            self.findShortestCycle(
                7, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 6], [6, 3]]
            )
            == 3
        )
        assert self.findShortestCycle(4, [[0, 1], [0, 2]]) == -1
