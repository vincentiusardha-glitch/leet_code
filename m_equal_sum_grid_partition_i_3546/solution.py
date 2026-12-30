# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3546.Equal%20Sum%20Grid%20Partition%20I


class Solution:
    def canPartitionGrid(self, grid: list[list[int]]) -> bool:
        s = sum(sum(row) for row in grid)
        if s % 2:
            return False
        pre = 0
        for i, row in enumerate(grid):
            pre += sum(row)
            if pre * 2 == s and i != len(grid) - 1:
                return True
        pre = 0
        for j, col in enumerate(zip(*grid)):
            pre += sum(col)
            if pre * 2 == s and j != len(grid[0]) - 1:
                return True
        return False

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.canPartitionGrid([[1, 4], [2, 3]]) == True
        assert self.canPartitionGrid([[1, 3], [2, 4]]) == False
