class Solution:
    def profitableSchemes(
        self, n: int, minProfit: int, group: list[int], profit: list[int]
    ) -> int:
        dp = [[0] * (minProfit + 1) for _ in range(n + 1)]
        dp[0][0] = 1
        for people, gain in zip(group, profit):
            for used in range(n, people - 1, -1):
                for p, count in enumerate(dp[used - people]):
                    nxt = min(minProfit, p + gain)
                    dp[used][nxt] = (dp[used][nxt] + count) % 1000000007
        return sum(row[-1] for row in dp) % 1000000007

    def run(self):
        # Time Complexity: O(jobs * n * (minProfit+1))
        # Space Complexity: O(n * (minProfit+1))

        assert self.profitableSchemes(5, 3, [2, 2], [2, 3]) == 2
        assert self.profitableSchemes(1, 0, [1], [0]) == 2
        assert self.profitableSchemes(10, 5, [2, 3, 5], [6, 7, 8]) == 7
