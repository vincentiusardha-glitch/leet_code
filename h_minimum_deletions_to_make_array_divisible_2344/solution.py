# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2344.Minimum%20Deletions%20to%20Make%20Array%20Divisible
from math import gcd


class Solution:
    def minOperations(self, nums: list[int], numsDivide: list[int]) -> int:
        x = numsDivide[0]
        for v in numsDivide[1:]:
            x = gcd(x, v)
        nums.sort()
        for i, v in enumerate(nums):
            if x % v == 0:
                return i
        return -1

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.minOperations([2, 3, 2, 4, 3], [9, 6, 9, 3, 15]) == 2
        assert self.minOperations([4, 3, 6], [8, 2, 6, 10]) == -1
