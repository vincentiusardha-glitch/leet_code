# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3891.Minimum%20Increase%20to%20Maximize%20Special%20Indices
from functools import cache


class Solution:
    def minIncrease(self, nums: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if i >= len(nums) - 1:
                return 0
            cost = max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i])
            ans = cost + dfs(i + 2, j)
            if j:
                ans = min(ans, dfs(i + 1, 0))
            return ans

        return dfs(1, len(nums) & 1 ^ 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minIncrease([1, 2, 2]) == 1
        assert self.minIncrease([2, 1, 1, 3]) == 2
        assert self.minIncrease([5, 2, 1, 4, 3]) == 4
