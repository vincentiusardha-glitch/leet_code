# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2091.Removing%20Minimum%20and%20Maximum%20From%20Array


class Solution:
    def minimumDeletions(self, nums: list[int]) -> int:
        mi = mx = 0
        for i, num in enumerate(nums):
            if num < nums[mi]:
                mi = i
            if num > nums[mx]:
                mx = i
        if mi > mx:
            mi, mx = mx, mi
        return min(mx + 1, len(nums) - mi, mi + 1 + len(nums) - mx)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumDeletions([2, 10, 7, 5, 4, 1, 8, 6]) == 5
        assert self.minimumDeletions([0, -4, 19, 1, 8, -2, -3, 5]) == 3
        assert self.minimumDeletions([101]) == 1
