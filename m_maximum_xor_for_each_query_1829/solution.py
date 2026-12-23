# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1829.Maximum%20XOR%20for%20Each%20Query
from functools import reduce
from operator import xor


class Solution:
    def getMaximumXor(self, nums: list[int], maximumBit: int) -> list[int]:
        ans = []
        xs = reduce(xor, nums)
        for x in nums[::-1]:
            k = 0
            for i in range(maximumBit - 1, -1, -1):
                if (xs >> i & 1) == 0:
                    k |= 1 << i
            ans.append(k)
            xs ^= x
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.getMaximumXor([0, 1, 1, 3], 2) == [0, 3, 2, 3]
        assert self.getMaximumXor([2, 3, 4, 7], 3) == [5, 2, 6, 5]
        assert self.getMaximumXor([0, 1, 2, 2, 5, 7], 3) == [4, 3, 6, 4, 6, 7]
