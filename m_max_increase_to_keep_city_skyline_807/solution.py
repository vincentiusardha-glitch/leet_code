# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0807.Max%20Increase%20to%20Keep%20City%20Skyline


class Solution:
    def maxIncreaseKeepingSkyline(self, grid: list[list[int]]) -> int:
        row_max = [max(row) for row in grid]
        col_max = [max(col) for col in zip(*grid)]
        return sum(
            min(row_max[i], col_max[j]) - x
            for i, row in enumerate(grid)
            for j, x in enumerate(row)
        )

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.maxIncreaseKeepingSkyline([[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]) == 35
        assert self.maxIncreaseKeepingSkyline([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 0
