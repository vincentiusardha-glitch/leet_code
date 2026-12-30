# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3689.Maximum%20Total%20Subarray%20Value%20I


class Solution:
    def maxTotalValue(self, nums: list[int], k: int) -> int:
        return k * (max(nums) - min(nums))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxTotalValue([1, 3, 2], 2) == 4
        assert self.maxTotalValue([4, 2, 5, 1], 3) == 12
