# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1675.Minimize%20Deviation%20in%20Array
from math import inf
from heapq import heapify, heappop, heappush


class Solution:
    def minimumDeviation(self, nums: list[int]) -> int:
        h = []
        mi = inf
        for v in nums:
            if v & 1:
                v <<= 1
            h.append(-v)
            mi = min(mi, v)
        heapify(h)
        ans = -h[0] - mi
        while h[0] % 2 == 0:
            x = heappop(h) // 2
            heappush(h, x)
            mi = min(mi, -x)
            ans = min(ans, -h[0] - mi)
        return ans

    def run(self):
        # Time Complexity: O(n log V)
        # Space Complexity: O(n)

        assert self.minimumDeviation([1, 2, 3, 4]) == 1
        assert self.minimumDeviation([4, 1, 5, 20, 3]) == 3
        assert self.minimumDeviation([2, 10, 8]) == 3
