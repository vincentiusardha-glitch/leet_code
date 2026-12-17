class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [1] + [0] * len(t)
        for c in s:
            for i in range(len(t), 0, -1):
                if t[i - 1] == c:
                    dp[i] += dp[i - 1]
        return dp[-1]

    def run(self):
        # Time Complexity: O(m * n)
        # Space Complexity: O(n) for n target letters

        assert self.numDistinct("rabbbit", "rabbit") == 3
        assert self.numDistinct("a", "aa") == 0
        assert self.numDistinct("babgbag", "bag") == 5
