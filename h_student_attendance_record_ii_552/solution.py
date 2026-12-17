class Solution:
    def checkRecord(self, n: int) -> int:
        mod = 10**9 + 7
        # Index by total absences and trailing late days.
        dp = [[1, 0, 0], [0, 0, 0]]
        for _ in range(n):
            present = sum(dp[0]) % mod
            dp = [
                [present, dp[0][0], dp[0][1]],
                [(sum(dp[1]) + present) % mod, dp[1][0], dp[1][1]],
            ]
        return (sum(dp[0]) + sum(dp[1])) % mod

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.checkRecord(1) == 3
        assert self.checkRecord(2) == 8
        assert self.checkRecord(3) == 19
        assert self.checkRecord(10101) == 183236316
