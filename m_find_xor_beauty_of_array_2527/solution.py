# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2527.Find%20Xor-Beauty%20of%20Array
from functools import reduce
from operator import xor


class Solution:
    def xorBeauty(self, nums: list[int]) -> int:
        return reduce(xor, nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.xorBeauty([1, 4]) == 5
        assert self.xorBeauty([15, 45, 20, 2, 34, 35, 5, 44, 32, 30]) == 34
