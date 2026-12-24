# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2997.Minimum%20Number%20of%20Operations%20to%20Make%20Array%20XOR%20Equal%20to%20K
from functools import reduce
from operator import xor


class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        return reduce(xor, nums, k).bit_count()

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations([2, 1, 3, 4], 1) == 2
        assert self.minOperations([2, 0, 2, 0], 0) == 0
