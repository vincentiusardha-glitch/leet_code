# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0073.Set%20Matrix%20Zeroes


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        row = [False] * m
        col = [False] * n
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row[i] = col[j] = True
        for i in range(m):
            for j in range(n):
                if row[i] or col[j]:
                    matrix[i][j] = 0

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(m+n)

        items = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        self.setZeroes(items)
        assert items == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
        items = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
        self.setZeroes(items)
        assert items == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
