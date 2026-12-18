# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1354.Construct%20Target%20Array%20With%20Multiple%20Sums
from heapq import heapify, heappop, heappush


class Solution:
    def isPossible(self, target: list[int]) -> bool:
        s = sum(target)
        pq = [-x for x in target]
        heapify(pq)
        while -pq[0] > 1:
            mx = -heappop(pq)
            t = s - mx
            if t == 0 or mx - t < 1:
                return False
            x = (mx % t) or t
            heappush(pq, -x)
            s = s - mx + x
        return True

    def run(self):
        # Time Complexity: O(n log V)
        # Space Complexity: O(n)

        assert self.isPossible([9, 3, 5]) is True
        assert self.isPossible([1, 1, 1, 2]) is False
        assert self.isPossible([8, 5]) is True
