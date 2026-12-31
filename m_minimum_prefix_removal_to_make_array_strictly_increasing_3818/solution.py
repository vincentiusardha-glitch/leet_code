# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3818.Minimum%20Prefix%20Removal%20to%20Make%20Array%20Strictly%20Increasing


class Solution:
    def minimumPrefixLength(self, nums: list[int]) -> int:
        for i in range(len(nums) - 1, 0, -1):
            if nums[i - 1] >= nums[i]:
                return i
        return 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumPrefixLength([1, -1, 2, 3, 3, 4, 5]) == 4
        assert self.minimumPrefixLength([4, 3, -2, -5]) == 3
        assert self.minimumPrefixLength([1, 2, 3, 4]) == 0
