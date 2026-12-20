# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0162.Find%20Peak%20Element


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) >> 1
            if nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1
        return left

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.findPeakElement([1,2,3,1]) == 2
        assert self.findPeakElement([1,2,1,3,5,6,4]) in (1,5)
