# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3196.Maximize%20Total%20Cost%20of%20Alternating%20Subarrays
from functools import cache


class Solution:
    def maximumTotalCost(self, nums: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if i >= len(nums):
                return 0
            ans = nums[i] + dfs(i + 1, 1)
            if j == 1:
                ans = max(ans, -nums[i] + dfs(i + 1, 0))
            return ans

        return dfs(0, 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumTotalCost([1, -2, 3, 4]) == 10
        assert self.maximumTotalCost([1, -1, 1, -1]) == 4
        assert self.maximumTotalCost([0]) == 0
        assert self.maximumTotalCost([1, -1]) == 2
