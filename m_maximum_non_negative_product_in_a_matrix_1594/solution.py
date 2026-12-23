# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1594.Maximum%20Non%20Negative%20Product%20in%20a%20Matrix
from math import inf


class Solution:
    def maxProductPath(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        f = [[[0, 0] for _ in range(n)] for _ in range(m)]

        for i in range(m):
            for j in range(n):
                x = grid[i][j]
                if i == 0 and j == 0:
                    f[i][j][0] = x
                    f[i][j][1] = x
                    continue

                mn, mx = inf, -inf

                if i > 0:
                    a, b = f[i - 1][j]
                    mn = min(mn, a * x, b * x)
                    mx = max(mx, a * x, b * x)

                if j > 0:
                    a, b = f[i][j - 1]
                    mn = min(mn, a * x, b * x)
                    mx = max(mx, a * x, b * x)

                f[i][j][0], f[i][j][1] = mn, mx

        ans = f[m - 1][n - 1][1]
        mod = 10**9 + 7
        return -1 if ans < 0 else ans % mod

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.maxProductPath([[-1, -2, -3], [-2, -3, -3], [-3, -3, -2]]) == -1
        assert self.maxProductPath([[1, -2, 1], [1, -2, 1], [3, -4, 1]]) == 8
        assert self.maxProductPath([[1, 3], [0, -4]]) == 0
