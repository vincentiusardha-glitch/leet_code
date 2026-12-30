# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3275.K-th%20Nearest%20Obstacle%20Queries
from heapq import heappop, heappush


class Solution:
    def resultsArray(self, queries: list[list[int]], k: int) -> list[int]:
        ans = []
        pq = []
        for i, (x, y) in enumerate(queries):
            heappush(pq, -(abs(x) + abs(y)))
            if i >= k:
                heappop(pq)
            ans.append(-pq[0] if i >= k - 1 else -1)
        return ans

    def run(self):
        # Time Complexity: O(nlog(k))
        # Space Complexity: O(k)

        assert self.resultsArray([[1, 2], [3, 4], [2, 3], [-3, 0]], 2) == [-1, 7, 5, 3]
        assert self.resultsArray([[5, 5], [4, 4], [3, 3]], 1) == [10, 8, 6]
