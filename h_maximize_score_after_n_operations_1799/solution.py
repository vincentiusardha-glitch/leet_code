# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1799.Maximize%20Score%20After%20N%20Operations
from math import gcd


class Solution:
    def maxScore(self, nums: list[int]) -> int:
        m = len(nums)
        f = [0] * (1 << m)
        g = [[0] * m for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                g[i][j] = gcd(nums[i], nums[j])
        for k in range(1 << m):
            if (cnt := k.bit_count()) % 2 == 0:
                for i in range(m):
                    if k >> i & 1:
                        for j in range(i + 1, m):
                            if k >> j & 1:
                                f[k] = max(
                                    f[k],
                                    f[k ^ (1 << i) ^ (1 << j)] + cnt // 2 * g[i][j],
                                )
        return f[-1]

    def run(self):
        # Time Complexity: O(n^2*2^n)
        # Space Complexity: O(2^n)

        assert self.maxScore([1, 2]) == 1
        assert self.maxScore([3, 4, 6, 8]) == 11
        assert self.maxScore([1, 2, 3, 4, 5, 6]) == 14
