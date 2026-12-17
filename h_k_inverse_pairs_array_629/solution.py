class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        dp = [1] + [0] * k
        for size in range(1, n + 1):
            # Inserting the largest element adds zero through size-1 inversions.
            new = []
            window = 0
            for j in range(k + 1):
                window += dp[j]
                if j >= size:
                    window -= dp[j - size]
                new.append(window % 1000000007)
            dp = new
        return dp[k]

    def run(self):
        # Time Complexity: O(n*(k+1))
        # Space Complexity: O(k+1)

        assert self.kInversePairs(3, 1) == 2
        assert self.kInversePairs(3, 0) == 1
        assert self.kInversePairs(3, 4) == 0
