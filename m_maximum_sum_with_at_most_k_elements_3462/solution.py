# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3462.Maximum%20Sum%20With%20at%20Most%20K%20Elements
from heapq import heappop, heappush


class Solution:
    def maxSum(self, grid: list[list[int]], limits: list[int], k: int) -> int:
        pq = []
        for nums, limit in zip(grid, limits):
            nums.sort()
            for _ in range(limit):
                heappush(pq, nums.pop())
                if len(pq) > k:
                    heappop(pq)
        return sum(pq)

    def run(self):
        # Time Complexity: O(nm(log(m)+log(k)))
        # Space Complexity: O(k)

        assert self.maxSum([[1, 2], [3, 4]], [1, 2], 2) == 7
        assert self.maxSum([[5, 3, 7], [8, 2, 6]], [2, 2], 3) == 21
