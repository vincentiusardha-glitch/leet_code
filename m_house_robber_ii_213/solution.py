# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0213.House%20Robber%20II


class Solution:
    def rob(self, nums: list[int]) -> int:
        def _rob(nums):
            f = g = 0
            for x in nums:
                f, g = max(f, g), f + x
            return max(f, g)

        if len(nums) == 1:
            return nums[0]
        return max(_rob(nums[1:]), _rob(nums[:-1]))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.rob([2, 3, 2]) == 3
        assert self.rob([1, 2, 3, 1]) == 4
        assert self.rob([1, 2, 3]) == 3
