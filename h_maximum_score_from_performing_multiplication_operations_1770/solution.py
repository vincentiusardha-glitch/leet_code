# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1770.Maximum%20Score%20from%20Performing%20Multiplication%20Operations
from functools import cache


class Solution:
    def maximumScore(self, nums: list[int], multipliers: list[int]) -> int:
        @cache
        def f(i, j, k):
            if k >= m or i >= n or j < 0:
                return 0
            a = f(i + 1, j, k + 1) + nums[i] * multipliers[k]
            b = f(i, j - 1, k + 1) + nums[j] * multipliers[k]
            return max(a, b)

        n = len(nums)
        m = len(multipliers)
        return f(0, n - 1, 0)

    def run(self):
        # Time Complexity: O(m^2)
        # Space Complexity: O(m^2)

        assert self.maximumScore([1, 2, 3], [3, 2, 1]) == 14
        assert self.maximumScore([-5, -3, -3, -2, 7, 1], [-10, -5, 3, 4, 6]) == 102
