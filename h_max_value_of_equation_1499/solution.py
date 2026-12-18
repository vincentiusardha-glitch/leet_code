# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1499.Max%20Value%20of%20Equation
from math import inf
from heapq import heappop, heappush


class Solution:
    def findMaxValueOfEquation(self, points: list[list[int]], k: int) -> int:
        ans = -inf
        pq = []
        for x, y in points:
            while pq and x - pq[0][1] > k:
                heappop(pq)
            if pq:
                ans = max(ans, x + y - pq[0][0])
            heappush(pq, (x - y, x))
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.findMaxValueOfEquation([[1, 3], [2, 0], [5, 10], [6, -10]], 1) == 4
        assert self.findMaxValueOfEquation([[0, 0], [3, 0], [9, 2]], 3) == 3
