# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2371.Minimize%20Maximum%20Value%20in%20a%20Grid


class Solution:
    def minScore(self, grid: list[list[int]]) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        nums = [(v, i, j) for i, row in enumerate(grid) for j, v in enumerate(row)]
        nums.sort()
        row_max = [0] * m
        col_max = [0] * n
        ans = [[0] * n for _ in range(m)]
        for _, i, j in nums:
            ans[i][j] = max(row_max[i], col_max[j]) + 1
            row_max[i] = col_max[j] = ans[i][j]
        return ans

    def run(self):
        # Time Complexity: O(m*n* log (m*n))
        # Space Complexity: O(m*n)

        assert self.minScore([[3, 1], [2, 5]]) == [[2, 1], [1, 2]]
        assert self.minScore([[10]]) == [[1]]
