# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2406.Divide%20Intervals%20Into%20Minimum%20Number%20of%20Groups
from heapq import heappop, heappush


class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        q = []
        for left, right in sorted(intervals):
            if q and q[0] < left:
                heappop(q)
            heappush(q, right)
        return len(q)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.minGroups([[5, 10], [6, 8], [1, 5], [2, 3], [1, 10]]) == 3
        assert self.minGroups([[1, 3], [5, 6], [8, 10], [11, 13]]) == 1
