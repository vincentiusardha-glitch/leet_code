# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2530.Maximal%20Score%20After%20Applying%20K%20Operations
from math import ceil
from heapq import heapify, heappop, heappush


class Solution:
    def maxKelements(self, nums: list[int], k: int) -> int:
        h = [-v for v in nums]
        heapify(h)
        ans = 0
        for _ in range(k):
            v = -heappop(h)
            ans += v
            heappush(h, -(ceil(v / 3)))
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxKelements([10, 10, 10, 10, 10], 5) == 50
        assert self.maxKelements([1, 10, 3, 3, 3], 3) == 17
