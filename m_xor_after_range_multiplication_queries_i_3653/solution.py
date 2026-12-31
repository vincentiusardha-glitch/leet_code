# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3653.XOR%20After%20Range%20Multiplication%20Queries%20I
from functools import reduce
from operator import xor


class Solution:
    def xorAfterQueries(self, nums: list[int], queries: list[list[int]]) -> int:
        mod = 10**9 + 7
        for l, r, k, v in queries:
            for idx in range(l, r + 1, k):
                nums[idx] = nums[idx] * v % mod
        return reduce(xor, nums)

    def run(self):
        # Time Complexity: O(qfrac{n}{k})
        # Space Complexity: O(1)

        assert self.xorAfterQueries([1, 1, 1], [[0, 2, 1, 4]]) == 4
        assert self.xorAfterQueries([2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]]) == 31
