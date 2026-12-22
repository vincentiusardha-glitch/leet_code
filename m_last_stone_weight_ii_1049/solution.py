# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1049.Last%20Stone%20Weight%20II


class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        s = sum(stones)
        m, n = len(stones), s >> 1
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(n + 1):
                dp[i][j] = dp[i - 1][j]
                if stones[i - 1] <= j:
                    dp[i][j] = max(
                        dp[i][j], dp[i - 1][j - stones[i - 1]] + stones[i - 1]
                    )
        return s - 2 * dp[-1][-1]

    def run(self):
        # Time Complexity: O(n*sum)
        # Space Complexity: O(n*sum)

        assert self.lastStoneWeightII([2, 7, 4, 1, 8, 1]) == 1
        assert self.lastStoneWeightII([31, 26, 33, 21, 40]) == 5
