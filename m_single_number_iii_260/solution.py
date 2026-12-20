# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0260.Single%20Number%20III
from functools import reduce
from operator import xor


class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xs = reduce(xor, nums)
        a = 0
        lb = xs & -xs
        for x in nums:
            if x & lb:
                a ^= x
        b = xs ^ a
        return [a, b]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert sorted(self.singleNumber([1, 2, 1, 3, 2, 5])) == sorted([3, 5])
        assert sorted(self.singleNumber([-1, 0])) == sorted([-1, 0])
        assert sorted(self.singleNumber([0, 1])) == sorted([1, 0])
