# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2905.Find%20Indices%20With%20Index%20and%20Value%20Difference%20II


class Solution:
    def findIndices(
        self, nums: list[int], indexDifference: int, valueDifference: int
    ) -> list[int]:
        mi = mx = 0
        for i in range(indexDifference, len(nums)):
            j = i - indexDifference
            if nums[j] < nums[mi]:
                mi = j
            if nums[j] > nums[mx]:
                mx = j
            if nums[i] - nums[mi] >= valueDifference:
                return [mi, i]
            if nums[mx] - nums[i] >= valueDifference:
                return [mx, i]
        return [-1, -1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findIndices([5, 1, 4, 1], 2, 4) == [0, 3]
        assert self.findIndices([2, 1], 0, 0) == [0, 0]
        assert self.findIndices([1, 2, 3], 2, 4) == [-1, -1]
