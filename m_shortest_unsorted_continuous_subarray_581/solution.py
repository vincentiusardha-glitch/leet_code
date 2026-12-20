# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0581.Shortest%20Unsorted%20Continuous%20Subarray


class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        arr = sorted(nums)
        l, r = 0, len(nums) - 1
        while l <= r and nums[l] == arr[l]:
            l += 1
        while l <= r and nums[r] == arr[r]:
            r -= 1
        return r - l + 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findUnsortedSubarray([2, 6, 4, 8, 10, 9, 15]) == 5
        assert self.findUnsortedSubarray([1, 2, 3, 4]) == 0
        assert self.findUnsortedSubarray([1]) == 0
