# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3828.Final%20Element%20After%20Subarray%20Deletions


class Solution:
    def finalElement(self, nums: list[int]) -> int:
        return max(nums[0], nums[-1])

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.finalElement([1, 5, 2]) == 2
        assert self.finalElement([3, 7]) == 7
