# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1548.The%20Most%20Similar%20Path%20in%20a%20Graph
from math import inf


class Solution:
    def mostSimilar(
        self, n: int, roads: list[list[int]], names: list[str], targetPath: list[str]
    ) -> list[int]:
        g = [[] for _ in range(n)]
        for a, b in roads:
            g[a].append(b)
            g[b].append(a)
        m = len(targetPath)
        f = [[inf] * n for _ in range(m)]
        pre = [[-1] * n for _ in range(m)]
        for j, s in enumerate(names):
            f[0][j] = targetPath[0] != s
        for i in range(1, m):
            for j in range(n):
                for k in g[j]:
                    if (t := f[i - 1][k] + (targetPath[i] != names[j])) < f[i][j]:
                        f[i][j] = t
                        pre[i][j] = k
        k = 0
        mi = inf
        for j in range(n):
            if f[-1][j] < mi:
                mi = f[-1][j]
                k = j
        ans = [0] * m
        for i in range(m - 1, -1, -1):
            ans[i] = k
            k = pre[i][k]
        return ans

    def run(self):
        # Time Complexity: O(m*(n+e))
        # Space Complexity: O(m*n+e)

        roads = [[0, 2], [0, 3], [1, 2], [1, 3], [1, 4], [2, 4]]
        names = ["ATL", "PEK", "LAX", "DXB", "HND"]
        target = ["ATL", "DXB", "HND", "LAX"]
        path = self.mostSimilar(5, roads, names, target)
        assert len(path) == 4 and all(
            sorted([a, b]) in roads for a, b in zip(path, path[1:])
        )
        assert sum(names[u] != name for u, name in zip(path, target)) == 1
        assert self.mostSimilar(2, [[0, 1]], ["ABC", "DEF"], ["DEF", "ABC"]) == [1, 0]
