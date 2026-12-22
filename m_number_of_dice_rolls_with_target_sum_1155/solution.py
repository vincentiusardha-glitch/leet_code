# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1155.Number%20of%20Dice%20Rolls%20With%20Target%20Sum


class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        f = [[0] * (target + 1) for _ in range(n + 1)]
        f[0][0] = 1
        mod = 10**9 + 7
        for i in range(1, n + 1):
            for j in range(1, min(i * k, target) + 1):
                for h in range(1, min(j, k) + 1):
                    f[i][j] = (f[i][j] + f[i - 1][j - h]) % mod
        return f[n][target]

    def run(self):
        # Time Complexity: O(n*k*target)
        # Space Complexity: O(n*target)

        assert self.numRollsToTarget(1, 6, 3) == 1
        assert self.numRollsToTarget(2, 6, 7) == 6
        assert self.numRollsToTarget(30, 30, 500) == 222616187
