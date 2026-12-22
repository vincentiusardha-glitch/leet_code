# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0978.Longest%20Turbulent%20Subarray
from itertools import pairwise


class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        ans = f = g = 1
        for a, b in pairwise(arr):
            ff = g + 1 if a < b else 1
            gg = f + 1 if a > b else 1
            f, g = ff, gg
            ans = max(ans, f, g)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxTurbulenceSize([9, 4, 2, 10, 7, 8, 8, 1, 9]) == 5
        assert self.maxTurbulenceSize([4, 8, 12, 16]) == 2
        assert self.maxTurbulenceSize([100]) == 1
