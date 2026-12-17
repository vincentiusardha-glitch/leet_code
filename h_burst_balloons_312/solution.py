class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        values = [1] + nums + [1]
        n = len(values)
        dp = [[0] * n for _ in range(n)]
        for width in range(2, n):
            for left in range(n - width):
                right = left + width
                # Choose the last balloon inside the open interval.
                product = values[left] * values[right]
                dp[left][right] = max(
                    dp[left][k] + dp[k][right] + product * values[k]
                    for k in range(left + 1, right)
                )
        return dp[0][-1]

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.maxCoins([3, 1, 5, 8]) == 167
        assert self.maxCoins([1, 5]) == 10
        assert self.maxCoins([0]) == 0
        assert self.maxCoins([7]) == 7
