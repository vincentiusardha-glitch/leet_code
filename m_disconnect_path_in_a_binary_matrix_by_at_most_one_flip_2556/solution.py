# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2556.Disconnect%20Path%20in%20a%20Binary%20Matrix%20by%20at%20Most%20One%20Flip


class Solution:
    def isPossibleToCutPath(self, grid: list[list[int]]) -> bool:
        def dfs(i, j):
            if i >= m or j >= n or grid[i][j] == 0:
                return False
            grid[i][j] = 0
            if i == m - 1 and j == n - 1:
                return True
            return dfs(i + 1, j) or dfs(i, j + 1)

        m, n = len(grid), len(grid[0])
        a = dfs(0, 0)
        grid[0][0] = grid[-1][-1] = 1
        b = dfs(0, 0)
        return not (a and b)

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.isPossibleToCutPath([[1, 1, 1], [1, 0, 0], [1, 1, 1]]) == True
        assert self.isPossibleToCutPath([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == False
