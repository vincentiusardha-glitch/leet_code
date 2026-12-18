# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1970.Last%20Day%20Where%20You%20Can%20Still%20Cross
from itertools import pairwise


class Solution:
    def latestDayToCross(self, row: int, col: int, cells: list[list[int]]) -> int:
        def check(k: int) -> bool:
            g = [[0] * col for _ in range(row)]
            for i, j in cells[:k]:
                g[i - 1][j - 1] = 1
            q = [(0, j) for j in range(col) if g[0][j] == 0]
            for x, y in q:
                if x == row - 1:
                    return True
                for a, b in pairwise(dirs):
                    nx, ny = x + a, y + b
                    if 0 <= nx < row and 0 <= ny < col and g[nx][ny] == 0:
                        q.append((nx, ny))
                        g[nx][ny] = 1
            return False

        n = row * col
        l, r = 1, n
        dirs = (-1, 0, 1, 0, -1)
        while l < r:
            mid = (l + r + 1) >> 1
            if check(mid):
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(m*n* log (m*n))
        # Space Complexity: O(m*n)

        assert self.latestDayToCross(2, 2, [[1, 1], [2, 1], [1, 2], [2, 2]]) == 2
        assert self.latestDayToCross(2, 2, [[1, 1], [1, 2], [2, 1], [2, 2]]) == 1
        assert (
            self.latestDayToCross(
                3,
                3,
                [
                    [1, 2],
                    [2, 1],
                    [3, 3],
                    [2, 2],
                    [1, 1],
                    [1, 3],
                    [2, 3],
                    [3, 2],
                    [3, 1],
                ],
            )
            == 3
        )
