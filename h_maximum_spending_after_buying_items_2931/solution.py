# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2931.Maximum%20Spending%20After%20Buying%20Items
from heapq import heapify, heappop, heappush


class Solution:
    def maxSpending(self, values: list[list[int]]) -> int:
        n = len(values[0])
        pq = [(row[-1], i, n - 1) for i, row in enumerate(values)]
        heapify(pq)
        ans = d = 0
        while pq:
            d += 1
            v, i, j = heappop(pq)
            ans += v * d
            if j:
                heappush(pq, (values[i][j - 1], i, j - 1))
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.maxSpending([[8, 5, 2], [6, 4, 1], [9, 7, 3]]) == 285
        assert self.maxSpending([[10, 8, 6, 4, 2], [9, 7, 5, 3, 2]]) == 386
