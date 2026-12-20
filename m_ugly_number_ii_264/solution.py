# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0264.Ugly%20Number%20II
from heapq import heappop, heappush


class Solution:
    def nthUglyNumber(self, n: int) -> int:
        h = [1]
        vis = {1}
        ans = 1
        for _ in range(n):
            ans = heappop(h)
            for v in [2, 3, 5]:
                nxt = ans * v
                if nxt not in vis:
                    vis.add(nxt)
                    heappush(h, nxt)
        return ans

    def run(self):
        # Time Complexity: O(n log(n+1))
        # Space Complexity: O(n)

        assert self.nthUglyNumber(10) == 12
        assert self.nthUglyNumber(1) == 1
