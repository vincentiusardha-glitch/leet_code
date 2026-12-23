# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1727.Largest%20Submatrix%20With%20Rearrangements


class Solution:
    def largestSubmatrix(self, matrix: list[list[int]]) -> int:
        for i in range(1, len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j]:
                    matrix[i][j] = matrix[i - 1][j] + 1
        ans = 0
        for row in matrix:
            row.sort(reverse=True)
            for j, v in enumerate(row, 1):
                ans = max(ans, j * v)
        return ans

    def run(self):
        # Time Complexity: O(mnlog(n))
        # Space Complexity: O(log(n))

        assert self.largestSubmatrix([[0, 0, 1], [1, 1, 1], [1, 0, 1]]) == 4
        assert self.largestSubmatrix([[1, 0, 1, 0, 1]]) == 3
        assert self.largestSubmatrix([[1, 1, 0], [1, 0, 1]]) == 2
