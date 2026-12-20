# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0540.Single%20Element%20in%20a%20Sorted%20Array


class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) >> 1
            if nums[mid] != nums[mid ^ 1]:
                r = mid
            else:
                l = mid + 1
        return nums[l]

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.singleNonDuplicate([1, 1, 2, 3, 3, 4, 4, 8, 8]) == 2
        assert self.singleNonDuplicate([3, 3, 7, 7, 10, 11, 11]) == 10
