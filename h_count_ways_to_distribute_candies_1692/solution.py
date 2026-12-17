# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1692.Count%20Ways%20to%20Distribute%20Candies


class Solution:
    def waysToDistribute(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        f = [[0] * (k + 1) for _ in range(n + 1)]
        f[0][0] = 1
        for i in range(1, n + 1):
            for j in range(1, k + 1):
                f[i][j] = (f[i - 1][j] * j + f[i - 1][j - 1]) % mod
        return f[n][k]

    def run(self):
        # Time Complexity: O(n*k)
        # Space Complexity: O(n*k)

        assert self.waysToDistribute(3, 2) == 3
        assert self.waysToDistribute(4, 2) == 7
        assert self.waysToDistribute(20, 5) == 206085257
