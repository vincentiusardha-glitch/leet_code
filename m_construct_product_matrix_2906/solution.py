# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2906.Construct%20Product%20Matrix


class Solution:
    def constructProductMatrix(self, grid: list[list[int]]) -> list[list[int]]:
        n, m = len(grid), len(grid[0])
        p = [[0] * m for _ in range(n)]
        mod = 12345
        suf = 1
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                p[i][j] = suf
                suf = suf * grid[i][j] % mod
        pre = 1
        for i in range(n):
            for j in range(m):
                p[i][j] = p[i][j] * pre % mod
                pre = pre * grid[i][j] % mod
        return p

    def run(self):
        # Time Complexity: O(nm)
        # Space Complexity: O(1)

        assert self.constructProductMatrix([[1, 2], [3, 4]]) == [[24, 12], [8, 6]]
        assert self.constructProductMatrix([[12345], [2], [1]]) == [[2], [0], [0]]
