# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1595.Minimum%20Cost%20to%20Connect%20Two%20Groups%20of%20Points
from math import inf


class Solution:
    def connectTwoGroups(self, cost: list[list[int]]) -> int:
        m, n = len(cost), len(cost[0])
        f = [[inf] * (1 << n) for _ in range(m + 1)]
        f[0][0] = 0
        for i in range(1, m + 1):
            for j in range(1 << n):
                for k in range(n):
                    if (j >> k & 1) == 0:
                        continue
                    c = cost[i - 1][k]
                    x = min(f[i][j ^ (1 << k)], f[i - 1][j], f[i - 1][j ^ (1 << k)]) + c
                    f[i][j] = min(f[i][j], x)
        return f[m][-1]

    def run(self):
        # Time Complexity: O(m*n*2^n)
        # Space Complexity: O(m*2^n)

        assert self.connectTwoGroups([[15, 96], [36, 2]]) == 17
        assert self.connectTwoGroups([[1, 3, 5], [4, 1, 1], [1, 5, 3]]) == 4
        assert (
            self.connectTwoGroups(
                [[2, 5, 1], [3, 4, 7], [8, 1, 2], [6, 2, 4], [3, 8, 8]]
            )
            == 10
        )
