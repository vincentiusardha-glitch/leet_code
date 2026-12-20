# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0198.House%20Robber
from functools import cache


class Solution:
    def rob(self, nums: list[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(nums):
                return 0
            return max(nums[i] + dfs(i + 2), dfs(i + 1))

        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.rob([1, 2, 3, 1]) == 4
        assert self.rob([2, 7, 9, 3, 1]) == 12
