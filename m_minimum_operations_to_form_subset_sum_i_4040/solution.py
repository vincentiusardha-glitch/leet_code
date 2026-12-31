# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4040.Minimum%20Operations%20to%20Form%20Subset%20Sum%20I
from math import inf


class Solution:
    def minOperations(self, nums: list[int], sum: int) -> int:
        f = [0] + [inf] * sum
        for x in nums:
            for w in range(sum, -1, -1):
                i, y = 0, x
                while y <= w:
                    f[w] = min(f[w], f[w - y] + i)
                    i += 1
                    y <<= 1
                i, y = 1, x >> 1
                while y > 0:
                    if y <= w:
                        f[w] = min(f[w], f[w - y] + i)
                    i += 1
                    y >>= 1
        return -1 if f[sum] == inf else f[sum]

    def run(self):
        # Time Complexity: O(n·S·log(S))
        # Space Complexity: O(S)

        assert self.minOperations([5, 6, 10], 4) == 3
        assert self.minOperations([10, 2], 13) == 3
        assert self.minOperations([6, 3], 8) == -1
