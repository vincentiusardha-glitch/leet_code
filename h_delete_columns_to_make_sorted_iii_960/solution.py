class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        n = len(strs[0])
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if all(row[j] <= row[i] for row in strs):
                    dp[i] = max(dp[i], dp[j] + 1)
        return n - max(dp)

    def run(self):
        # Time Complexity: O(rows * columns^2)
        # Space Complexity: O(columns)

        assert self.minDeletionSize(["babca", "bbazb"]) == 3
        assert self.minDeletionSize(["edcba"]) == 4
        assert self.minDeletionSize(["ghi", "def", "abc"]) == 0
