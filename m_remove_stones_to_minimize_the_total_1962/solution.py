# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1962.Remove%20Stones%20to%20Minimize%20the%20Total
from heapq import heapify, heapreplace


class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        pq = [-x for x in piles]
        heapify(pq)
        for _ in range(k):
            heapreplace(pq, pq[0] // 2)
        return -sum(pq)

    def run(self):
        # Time Complexity: O(n+klog(n))
        # Space Complexity: O(n)

        assert self.minStoneSum([5, 4, 9], 2) == 12
        assert self.minStoneSum([4, 3, 6, 7], 3) == 12
