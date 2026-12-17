# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1121.Divide%20Array%20Into%20Increasing%20Sequences
from itertools import groupby


class Solution:
    def canDivideIntoSubsequences(self, nums: list[int], k: int) -> bool:
        mx = max(len(list(x)) for _, x in groupby(nums))
        return mx * k <= len(nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canDivideIntoSubsequences([1, 2, 2, 3, 3, 4, 4], 3) is True
        assert self.canDivideIntoSubsequences([5, 6, 6, 7, 8], 3) is False
