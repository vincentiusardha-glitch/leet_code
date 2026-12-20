# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0435.Non-overlapping%20Intervals
from math import inf


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        ans = len(intervals)
        pre = -inf
        for l, r in intervals:
            if pre <= l:
                ans -= 1
                pre = r
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
        assert self.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
        assert self.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0
