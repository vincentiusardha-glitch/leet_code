# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2708.Maximum%20Strength%20of%20a%20Group
from math import inf


class Solution:
    def maxStrength(self, nums: list[int]) -> int:
        ans = -inf
        for i in range(1, 1 << len(nums)):
            t = 1
            for j, x in enumerate(nums):
                if i >> j & 1:
                    t *= x
            ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n)

        assert self.maxStrength([3, -1, -5, 2, 5, -9]) == 1350
        assert self.maxStrength([-4, -5, -4]) == 20
