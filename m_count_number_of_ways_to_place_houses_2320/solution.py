# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2320.Count%20Number%20of%20Ways%20to%20Place%20Houses


class Solution:
    def countHousePlacements(self, n: int) -> int:
        mod = 10**9 + 7
        f = [1] * n
        g = [1] * n
        for i in range(1, n):
            f[i] = g[i - 1]
            g[i] = (f[i - 1] + g[i - 1]) % mod
        v = f[-1] + g[-1]
        return v * v % mod

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countHousePlacements(1) == 4
        assert self.countHousePlacements(2) == 9
