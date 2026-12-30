# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3128.Right%20Triangles


class Solution:
    def numberOfRightTriangles(self, grid: list[list[int]]) -> int:
        rows = [0] * len(grid)
        cols = [0] * len(grid[0])
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                rows[i] += x
                cols[j] += x
        ans = 0
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x:
                    ans += (rows[i] - 1) * (cols[j] - 1)
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(m+n)

        assert self.numberOfRightTriangles([[0, 1, 0], [0, 1, 1], [0, 1, 0]]) == 2
        assert self.numberOfRightTriangles([[1, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 0]]) == 0
        assert self.numberOfRightTriangles([[1, 0, 1], [1, 0, 0], [1, 0, 0]]) == 2
