# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0931.Minimum%20Falling%20Path%20Sum


class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        f = [0] * n
        for row in matrix:
            g = [0] * n
            for j, x in enumerate(row):
                l, r = max(0, j - 1), min(n, j + 2)
                g[j] = min(f[l:r]) + x
            f = g
        return min(f)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minFallingPathSum([[2, 1, 3], [6, 5, 4], [7, 8, 9]]) == 13
        assert self.minFallingPathSum([[-19, 57], [-40, -5]]) == -59
