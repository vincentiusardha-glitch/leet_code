# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3909.Compare%20Sums%20of%20Bitonic%20Parts
from itertools import pairwise


class Solution:
    def compareBitonicSums(self, nums: list[int]) -> int:
        l, r = nums[0], sum(nums)
        for a, b in pairwise(nums):
            if a > b:
                break
            l += b
            r -= a
        if l == r:
            return -1
        return 0 if l > r else 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.compareBitonicSums([1, 3, 2, 1]) == 1
        assert self.compareBitonicSums([2, 4, 5, 2]) == 0
        assert self.compareBitonicSums([1, 2, 4, 3]) == -1
