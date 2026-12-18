# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2503.Maximum%20Number%20of%20Points%20From%20Grid%20Queries
from itertools import pairwise
from heapq import heappop, heappush


class Solution:
    def maxPoints(self, grid: list[list[int]], queries: list[int]) -> list[int]:
        m, n = len(grid), len(grid[0])
        qs = sorted((v, i) for i, v in enumerate(queries))
        ans = [0] * len(qs)
        q = [(grid[0][0], 0, 0)]
        cnt = 0
        vis = [[False] * n for _ in range(m)]
        vis[0][0] = True
        for v, k in qs:
            while q and q[0][0] < v:
                _, i, j = heappop(q)
                cnt += 1
                for a, b in pairwise((-1, 0, 1, 0, -1)):
                    x, y = i + a, j + b
                    if 0 <= x < m and 0 <= y < n and not vis[x][y]:
                        heappush(q, (grid[x][y], x, y))
                        vis[x][y] = True
            ans[k] = cnt
        return ans

    def run(self):
        # Time Complexity: O((m*n+q)* log (m*n+q))
        # Space Complexity: O(m*n+q)

        assert self.maxPoints([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]) == [5, 8, 1]
        assert self.maxPoints([[5, 2, 1], [1, 1, 2]], [3]) == [0]
