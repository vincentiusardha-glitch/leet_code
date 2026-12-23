# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1605.Find%20Valid%20Matrix%20Given%20Row%20and%20Column%20Sums


class Solution:
    def restoreMatrix(self, rowSum: list[int], colSum: list[int]) -> list[list[int]]:
        m, n = len(rowSum), len(colSum)
        ans = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                x = min(rowSum[i], colSum[j])
                ans[i][j] = x
                rowSum[i] -= x
                colSum[j] -= x
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        for rows, cols in [([3, 8], [4, 7]), ([5, 7, 10], [8, 6, 8])]:
            grid = self.restoreMatrix(rows[:], cols[:])
            assert list(map(sum, grid)) == rows
            assert list(map(sum, zip(*grid))) == cols
            assert all(x >= 0 for row in grid for x in row)
