# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1131.Maximum%20of%20Absolute%20Value%20Expression
from math import inf
from itertools import pairwise


class Solution:
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:
        dirs = (1, -1, -1, 1, 1)
        ans = -inf
        for a, b in pairwise(dirs):
            mx, mi = -inf, inf
            for i, (x, y) in enumerate(zip(arr1, arr2)):
                mx = max(mx, a * x + b * y + i)
                mi = min(mi, a * x + b * y + i)
                ans = max(ans, mx - mi)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxAbsValExpr([1, 2, 3, 4], [-1, 4, 5, 6]) == 13
        assert self.maxAbsValExpr([1, -2, -5, 0, 10], [0, -2, -1, -7, -4]) == 20
