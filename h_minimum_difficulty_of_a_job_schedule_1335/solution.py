# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1335.Minimum%20Difficulty%20of%20a%20Job%20Schedule
from math import inf


class Solution:
    def minDifficulty(self, jobDifficulty: list[int], d: int) -> int:
        n = len(jobDifficulty)
        f = [[inf] * (d + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i in range(1, n + 1):
            for j in range(1, min(d + 1, i + 1)):
                mx = 0
                for k in range(i, 0, -1):
                    mx = max(mx, jobDifficulty[k - 1])
                    f[i][j] = min(f[i][j], f[k - 1][j - 1] + mx)
        return -1 if f[n][d] >= inf else f[n][d]

    def run(self):
        # Time Complexity: O(n^2*d)
        # Space Complexity: O(n*d)

        assert self.minDifficulty([6, 5, 4, 3, 2, 1], 2) == 7
        assert self.minDifficulty([9, 9, 9], 4) == -1
        assert self.minDifficulty([1, 1, 1], 3) == 3
