# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0688.Knight%20Probability%20in%20Chessboard
from itertools import pairwise


class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        f = [[[0] * n for _ in range(n)] for _ in range(k + 1)]
        for i in range(n):
            for j in range(n):
                f[0][i][j] = 1
        for h in range(1, k + 1):
            for i in range(n):
                for j in range(n):
                    for a, b in pairwise((-2, -1, 2, 1, -2, 1, 2, -1, -2)):
                        x, y = i + a, j + b
                        if 0 <= x < n and 0 <= y < n:
                            f[h][i][j] += f[h - 1][x][y] / 8
        return f[k][row][column]

    def run(self):
        # Time Complexity: O(n^2*k)
        # Space Complexity: O(n^2*k)

        assert abs(self.knightProbability(3, 2, 0, 0) - 0.0625) < 1e-5
        assert abs(self.knightProbability(1, 0, 0, 0) - 1.0) < 1e-5
