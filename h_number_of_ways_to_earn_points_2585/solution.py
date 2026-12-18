# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2585.Number%20of%20Ways%20to%20Earn%20Points


class Solution:
    def waysToReachTarget(self, target: int, types: list[list[int]]) -> int:
        n = len(types)
        mod = 10**9 + 7
        f = [[0] * (target + 1) for _ in range(n + 1)]
        f[0][0] = 1
        for i in range(1, n + 1):
            count, marks = types[i - 1]
            for j in range(target + 1):
                for k in range(count + 1):
                    if j >= k * marks:
                        f[i][j] = (f[i][j] + f[i - 1][j - k * marks]) % mod
        return f[n][target]

    def run(self):
        # Time Complexity: O(n*k^2)
        # Space Complexity: O(n*k)

        assert self.waysToReachTarget(6, [[6, 1], [3, 2], [2, 3]]) == 7
        assert self.waysToReachTarget(5, [[50, 1], [50, 2], [50, 5]]) == 4
        assert self.waysToReachTarget(18, [[6, 1], [3, 2], [2, 3]]) == 1
