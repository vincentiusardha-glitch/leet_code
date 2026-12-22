# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1353.Maximum%20Number%20of%20Events%20That%20Can%20Be%20Attended
from math import inf
from collections import defaultdict
from heapq import heappop, heappush


class Solution:
    def maxEvents(self, events: list[list[int]]) -> int:
        g = defaultdict(list)
        l, r = inf, 0
        for s, e in events:
            g[s].append(e)
            l = min(l, s)
            r = max(r, e)
        pq = []
        ans = 0
        for s in range(l, r + 1):
            while pq and pq[0] < s:
                heappop(pq)
            for e in g[s]:
                heappush(pq, e)
            if pq:
                heappop(pq)
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O((n+D)*log(n+1))
        # Space Complexity: O(n)

        assert self.maxEvents([[1, 2], [2, 3], [3, 4]]) == 3
        assert self.maxEvents([[1, 2], [2, 3], [3, 4], [1, 2]]) == 4
