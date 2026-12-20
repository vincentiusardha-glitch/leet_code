# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0062.Unique%20Paths


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        f = [[0] * n for _ in range(m)]
        f[0][0] = 1
        for i in range(m):
            for j in range(n):
                if i:
                    f[i][j] += f[i - 1][j]
                if j:
                    f[i][j] += f[i][j - 1]
        return f[-1][-1]

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(m*n)

        assert self.uniquePaths(3, 7) == 28
        assert self.uniquePaths(3, 2) == 3
