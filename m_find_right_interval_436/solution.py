# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0436.Find%20Right%20Interval
from math import inf
from bisect import bisect_left


class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        n = len(intervals)
        ans = [-1] * n
        arr = sorted((st, i) for i, (st, _) in enumerate(intervals))
        for i, (_, ed) in enumerate(intervals):
            j = bisect_left(arr, (ed, -inf))
            if j < n:
                ans[i] = arr[j][1]
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findRightInterval([[1, 2]]) == [-1]
        assert self.findRightInterval([[3, 4], [2, 3], [1, 2]]) == [-1, 0, 1]
        assert self.findRightInterval([[1, 4], [2, 3], [3, 4]]) == [-1, 2, -1]
