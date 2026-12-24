# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2433.Find%20The%20Original%20Array%20of%20Prefix%20Xor
from itertools import pairwise


class Solution:
    def findArray(self, pref: list[int]) -> list[int]:
        return [a ^ b for a, b in pairwise([0] + pref)]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findArray([5, 2, 0, 3, 1]) == [5, 7, 2, 3, 2]
        assert self.findArray([13]) == [13]
