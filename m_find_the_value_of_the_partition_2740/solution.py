# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2740.Find%20the%20Value%20of%20the%20Partition
from itertools import pairwise


class Solution:
    def findValueOfPartition(self, nums: list[int]) -> int:
        nums.sort()
        return min(b - a for a, b in pairwise(nums))

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findValueOfPartition([1, 3, 2, 4]) == 1
        assert self.findValueOfPartition([100, 1, 10]) == 9
