# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1835.Find%20XOR%20Sum%20of%20All%20Pairs%20Bitwise%20AND
from functools import reduce
from operator import xor


class Solution:
    def getXORSum(self, arr1: list[int], arr2: list[int]) -> int:
        a = reduce(xor, arr1)
        b = reduce(xor, arr2)
        return a & b

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.getXORSum([1, 2, 3], [6, 5]) == 0
        assert self.getXORSum([12], [4]) == 4
