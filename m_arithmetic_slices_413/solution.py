# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0413.Arithmetic%20Slices
from itertools import pairwise


class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        ans = cnt = 0
        d = 3000
        for a, b in pairwise(nums):
            if b - a == d:
                cnt += 1
            else:
                d = b - a
                cnt = 0
            ans += cnt
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numberOfArithmeticSlices([1, 2, 3, 4]) == 3
        assert self.numberOfArithmeticSlices([1]) == 0
