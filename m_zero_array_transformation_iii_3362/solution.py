# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3362.Zero%20Array%20Transformation%20III
from heapq import heappop, heappush


class Solution:
    def maxRemoval(self, nums: list[int], queries: list[list[int]]) -> int:
        queries.sort()
        pq = []
        d = [0] * (len(nums) + 1)
        s = j = 0
        for i, x in enumerate(nums):
            s += d[i]
            while j < len(queries) and queries[j][0] <= i:
                heappush(pq, -queries[j][1])
                j += 1
            while s < x and pq and -pq[0] >= i:
                s += 1
                d[-heappop(pq) + 1] -= 1
            if s < x:
                return -1
        return len(pq)

    def run(self):
        # Time Complexity: O(n+mlog(m))
        # Space Complexity: O(n+m)

        assert self.maxRemoval([2, 0, 2], [[0, 2], [0, 2], [1, 1]]) == 1
        assert self.maxRemoval([1, 1, 1, 1], [[1, 3], [0, 2], [1, 3], [1, 2]]) == 2
        assert self.maxRemoval([1, 2, 3, 4], [[0, 3]]) == -1
