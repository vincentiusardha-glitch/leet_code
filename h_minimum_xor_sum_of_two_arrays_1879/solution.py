# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1879.Minimum%20XOR%20Sum%20of%20Two%20Arrays
from math import inf


class Solution:
    def minimumXORSum(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums2)
        f = [[inf] * (1 << n) for _ in range(n + 1)]
        f[0][0] = 0
        for i, x in enumerate(nums1, 1):
            for j in range(1 << n):
                for k in range(n):
                    if j >> k & 1:
                        f[i][j] = min(f[i][j], f[i - 1][j ^ (1 << k)] + (x ^ nums2[k]))
        return f[-1][-1]

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(2^n)

        assert self.minimumXORSum([1, 2], [2, 3]) == 2
        assert self.minimumXORSum([1, 0, 3], [5, 3, 4]) == 8
