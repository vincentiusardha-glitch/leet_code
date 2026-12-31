# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4113.Game%20of%20Divisible%20Sums
from functools import cache


class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(nums):
                return 0
            x = nums[i]
            res = x - dfs(i + 1) if x % 3 == 0 else x + dfs(i + 1)
            if i + 1 < len(nums):
                s = x + nums[i + 1]
                t = s - dfs(i + 2) if s % 3 == 0 else s + dfs(i + 2)
                res = max(res, t)
            return res

        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxDifference([3, 6, 4]) == 5
        assert self.maxDifference([6, 1, 2, 1, 2]) == 12
        assert self.maxDifference([3, 3, 4, 5]) == -3
