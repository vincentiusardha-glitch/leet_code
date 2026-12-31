# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3239.Minimum%20Number%20of%20Flips%20to%20Make%20Binary%20Grid%20Palindromic%20I


class Solution:
    def minFlips(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cnt1 = cnt2 = 0
        for row in grid:
            for j in range(n // 2):
                if row[j] != row[n - j - 1]:
                    cnt1 += 1
        for j in range(n):
            for i in range(m // 2):
                if grid[i][j] != grid[m - i - 1][j]:
                    cnt2 += 1
        return min(cnt1, cnt2)

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(1)

        assert self.minFlips([[1, 0, 0], [0, 0, 0], [0, 0, 1]]) == 2
        assert self.minFlips([[0, 1], [0, 1], [0, 0]]) == 1
        assert self.minFlips([[1], [0]]) == 0
