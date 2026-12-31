# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3603.Minimum%20Cost%20Path%20with%20Alternating%20Directions%20II
from math import inf


class Solution:
    def minCost(self, m: int, n: int, waitCost: list[list[int]]) -> int:
        dp = [inf] * n
        dp[0] = 0
        for i in range(m):
            for j in range(n):
                dp[j] = min(dp[j], dp[j - 1] if j else inf) + (i + 1) * (j + 1)
                if i + j:
                    dp[j] += waitCost[i][j]
        return dp[-1] - (waitCost[-1][-1] if m + n > 2 else 0)

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(n)

        assert self.minCost(1, 2, [[1, 2]]) == 3
        assert self.minCost(2, 2, [[3, 5], [2, 4]]) == 9
        assert self.minCost(2, 3, [[6, 1, 4], [3, 2, 5]]) == 16
