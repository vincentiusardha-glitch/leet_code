# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1000.Minimum%20Cost%20to%20Merge%20Stones
from math import inf
from itertools import accumulate


class Solution:
    def mergeStones(self, stones: list[int], K: int) -> int:
        n = len(stones)
        if (n - 1) % (K - 1):
            return -1
        s = list(accumulate(stones, initial=0))
        f = [[[inf] * (K + 1) for _ in range(n + 1)] for _ in range(n + 1)]
        for i in range(1, n + 1):
            f[i][i][1] = 0
        for l in range(2, n + 1):
            for i in range(1, n - l + 2):
                j = i + l - 1
                for k in range(1, K + 1):
                    for h in range(i, j):
                        f[i][j][k] = min(f[i][j][k], f[i][h][1] + f[h + 1][j][k - 1])
                f[i][j][1] = f[i][j][K] + s[j] - s[i - 1]
        return f[1][n][1]

    def run(self):
        # Time Complexity: O(n^3*k)
        # Space Complexity: O(n^2*k)

        assert self.mergeStones([3, 2, 4, 1], 2) == 20
        assert self.mergeStones([3, 2, 4, 1], 3) == -1
        assert self.mergeStones([3, 5, 1, 2, 6], 3) == 25
