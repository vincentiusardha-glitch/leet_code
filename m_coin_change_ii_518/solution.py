# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0518.Coin%20Change%20II


class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        m, n = len(coins), amount
        f = [[0] * (n + 1) for _ in range(m + 1)]
        f[0][0] = 1
        for i, x in enumerate(coins, 1):
            for j in range(n + 1):
                f[i][j] = f[i - 1][j]
                if j >= x:
                    f[i][j] += f[i][j - x]
        return f[m][n]

    def run(self):
        # Time Complexity: O(n*amount)
        # Space Complexity: O(n*amount)

        assert self.change(5, [1, 2, 5]) == 4
        assert self.change(3, [2]) == 0
        assert self.change(10, [10]) == 1
