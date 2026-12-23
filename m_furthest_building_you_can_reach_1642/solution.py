# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1642.Furthest%20Building%20You%20Can%20Reach
from heapq import heappop, heappush


class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        h = []
        for i, a in enumerate(heights[:-1]):
            b = heights[i + 1]
            d = b - a
            if d > 0:
                heappush(h, d)
                if len(h) > ladders:
                    bricks -= heappop(h)
                    if bricks < 0:
                        return i
        return len(heights) - 1

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.furthestBuilding([4, 2, 7, 6, 9, 14, 12], 5, 1) == 4
        assert self.furthestBuilding([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2) == 7
        assert self.furthestBuilding([14, 3, 19, 3], 17, 0) == 3
