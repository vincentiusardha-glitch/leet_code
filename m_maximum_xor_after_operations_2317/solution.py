# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2317.Maximum%20XOR%20After%20Operations
from functools import reduce
from operator import or_


class Solution:
    def maximumXOR(self, nums: list[int]) -> int:
        return reduce(or_, nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maximumXOR([3, 2, 4, 6]) == 7
        assert self.maximumXOR([1, 2, 3, 9, 2]) == 11
