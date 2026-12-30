# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3393.Count%20Paths%20With%20the%20Given%20XOR%20Value


class Solution:
    def countPathsWithXorValue(self, grid: list[list[int]], k: int) -> int:
        dp = [[0] * 16 for _ in grid[0]]
        dp[0][0] = 1
        for row in grid:
            left = [0] * 16
            for j, x in enumerate(row):
                left = dp[j] = [(dp[j][v ^ x] + left[v ^ x]) % 1_000_000_007 for v in range(16)]
        return dp[-1][k]

    def run(self):
        # Time Complexity: O(16*m*n)
        # Space Complexity: O(16*n)

        assert self.countPathsWithXorValue([[2, 1, 5], [7, 10, 0], [12, 6, 4]], 11) == 3
        assert self.countPathsWithXorValue([[1, 3, 3, 3], [0, 3, 3, 2], [3, 0, 1, 1]], 2) == 5
        assert self.countPathsWithXorValue([[1, 1, 1, 2], [3, 0, 3, 2], [3, 0, 2, 2]], 10) == 0
