# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2856.Minimum%20Array%20Length%20After%20Pair%20Removals
from collections import Counter
from heapq import heapify, heappop, heappush


class Solution:
    def minLengthAfterRemovals(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        pq = [-x for x in cnt.values()]
        heapify(pq)
        ans = len(nums)
        while len(pq) > 1:
            x, y = -heappop(pq), -heappop(pq)
            x -= 1
            y -= 1
            if x > 0:
                heappush(pq, -x)
            if y > 0:
                heappush(pq, -y)
            ans -= 2
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.minLengthAfterRemovals([1, 2, 3, 4]) == 0
        assert self.minLengthAfterRemovals([1, 1, 2, 2, 3, 3]) == 0
        assert self.minLengthAfterRemovals([1000000000, 1000000000]) == 2
        assert self.minLengthAfterRemovals([2, 3, 4, 4, 4]) == 1
