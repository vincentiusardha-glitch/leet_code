# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0442.Find%20All%20Duplicates%20in%20an%20Array


class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            while nums[i] != nums[nums[i] - 1]:
                nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
        return [v for i, v in enumerate(nums) if v != i + 1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert sorted(self.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) == sorted([2, 3])
        assert sorted(self.findDuplicates([1, 1, 2])) == sorted([1])
        assert sorted(self.findDuplicates([1])) == sorted([])
