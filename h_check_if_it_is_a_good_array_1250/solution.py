# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1250.Check%20If%20It%20Is%20a%20Good%20Array
from math import gcd
from functools import reduce


class Solution:
    def isGoodArray(self, nums: list[int]) -> bool:
        return reduce(gcd, nums) == 1

    def run(self):
        # Time Complexity: O(n* log V)
        # Space Complexity: O(1)

        assert self.isGoodArray([12, 5, 7, 23]) is True
        assert self.isGoodArray([29, 6, 10]) is True
        assert self.isGoodArray([3, 6]) is False
