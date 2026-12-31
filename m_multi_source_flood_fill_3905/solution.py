# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3905.Multi%20Source%20Flood%20Fill
from collections import defaultdict
from itertools import pairwise


class Solution:
    def colorGrid(self, n: int, m: int, sources: list[list[int]]) -> list[list[int]]:
        ans = [[0] * m for _ in range(n)]
        q = sources
        dirs = (-1, 0, 1, 0, -1)
        for r, c, color in q:
            ans[r][c] = color
        while q:
            vis = defaultdict(int)
            for r, c, color in q:
                for a, b in pairwise(dirs):
                    x, y = r + a, c + b
                    if not 0 <= x < n or not 0 <= y < m or ans[x][y]:
                        continue
                    vis[(x, y)] = max(vis[(x, y)], color)
            q.clear()
            for (x, y), color in vis.items():
                q.append((x, y, color))
                ans[x][y] = color
        return ans

    def run(self):
        # Time Complexity: O(n·m)
        # Space Complexity: O(n·m)

        assert self.colorGrid(3, 3, [[0, 0, 1], [2, 2, 2]]) == [[1, 1, 2], [1, 2, 2], [2, 2, 2]]
        assert self.colorGrid(3, 3, [[0, 1, 3], [1, 1, 5]]) == [[3, 3, 3], [5, 5, 5], [5, 5, 5]]
        assert self.colorGrid(2, 2, [[1, 1, 5]]) == [[5, 5], [5, 5]]
