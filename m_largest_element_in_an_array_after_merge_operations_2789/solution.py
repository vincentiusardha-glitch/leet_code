# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2789.Largest%20Element%20in%20an%20Array%20after%20Merge%20Operations


class Solution:
    def maxArrayValue(self, nums: list[int]) -> int:
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                nums[i] += nums[i + 1]
        return max(nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxArrayValue([2, 3, 7, 9, 3]) == 21
        assert self.maxArrayValue([5, 3, 3]) == 11
