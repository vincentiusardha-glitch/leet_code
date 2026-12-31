# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3914.Minimum%20Operations%20to%20Make%20Array%20Non%20Decreasing
from itertools import pairwise


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        return sum(max(a - b, 0) for a, b in pairwise(nums))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations([3, 3, 2, 1]) == 2
        assert self.minOperations([5, 1, 2, 3]) == 4
