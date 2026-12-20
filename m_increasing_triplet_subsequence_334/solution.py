# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0334.Increasing%20Triplet%20Subsequence
from math import inf


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        mi, mid = inf, inf
        for num in nums:
            if num > mid:
                return True
            if num <= mi:
                mi = num
            else:
                mid = num
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.increasingTriplet([1, 2, 3, 4, 5]) == True
        assert self.increasingTriplet([5, 4, 3, 2, 1]) == False
        assert self.increasingTriplet([2, 1, 5, 0, 4, 6]) == True
