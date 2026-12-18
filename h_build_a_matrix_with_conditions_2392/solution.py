# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2392.Build%20a%20Matrix%20With%20Conditions
from collections import defaultdict, deque


class Solution:
    def buildMatrix(
        self, k: int, rowConditions: list[list[int]], colConditions: list[list[int]]
    ) -> list[list[int]]:
        def f(cond):
            g = defaultdict(list)
            indeg = [0] * (k + 1)
            for a, b in cond:
                g[a].append(b)
                indeg[b] += 1
            q = deque([i for i, v in enumerate(indeg[1:], 1) if v == 0])
            res = []
            while q:
                for _ in range(len(q)):
                    i = q.popleft()
                    res.append(i)
                    for j in g[i]:
                        indeg[j] -= 1
                        if indeg[j] == 0:
                            q.append(j)
            return None if len(res) != k else res

        row = f(rowConditions)
        col = f(colConditions)
        if row is None or col is None:
            return []
        ans = [[0] * k for _ in range(k)]
        m = [0] * (k + 1)
        for i, v in enumerate(col):
            m[v] = i
        for i, v in enumerate(row):
            ans[i][m[v]] = v
        return ans

    def run(self):
        # Time Complexity: O(k^2+e)
        # Space Complexity: O(k^2+e)

        matrix = self.buildMatrix(3, [[1, 2], [3, 2]], [[2, 1], [3, 2]])
        assert sorted(x for row in matrix for x in row) == [0] * 6 + [1, 2, 3]
        pos = {x: (i, j) for i, row in enumerate(matrix) for j, x in enumerate(row)}
        assert max(pos[1][0], pos[3][0]) < pos[2][0]
        assert pos[3][1] < pos[2][1] < pos[1][1]
        assert self.buildMatrix(2, [[1, 2], [2, 1]], [[1, 2]]) == []
