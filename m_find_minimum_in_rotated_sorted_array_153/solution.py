# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0153.Find%20Minimum%20in%20Rotated%20Sorted%20Array


class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) >> 1
            if nums[mid] > nums[-1]:
                l = mid + 1
            else:
                r = mid
        return nums[l]

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.findMin([3, 4, 5, 1, 2]) == 1
        assert self.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
        assert self.findMin([11, 13, 15, 17]) == 11
