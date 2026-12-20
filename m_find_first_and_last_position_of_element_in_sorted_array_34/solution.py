# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0034.Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array
from bisect import bisect_left


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = bisect_left(nums, target)
        r = bisect_left(nums, target + 1)
        return [-1, -1] if l == r else [l, r - 1]

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]
        assert self.searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
        assert self.searchRange([], 0) == [-1, -1]
