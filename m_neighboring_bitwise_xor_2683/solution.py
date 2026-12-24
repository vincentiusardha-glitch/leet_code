# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2683.Neighboring%20Bitwise%20XOR
from functools import reduce
from operator import xor


class Solution:
    def doesValidArrayExist(self, derived: list[int]) -> bool:
        return reduce(xor, derived) == 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.doesValidArrayExist([1, 1, 0]) == True
        assert self.doesValidArrayExist([1, 1]) == True
        assert self.doesValidArrayExist([1, 0]) == False
