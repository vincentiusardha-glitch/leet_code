# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1274.Number%20of%20Ships%20in%20a%20Rectangle
from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int


# """
# This is Sea's API interface.
# You should not implement it, or speculate about its implementation
# """
# class Sea:
#    def hasShips(self, topRight: 'Point', bottomLeft: 'Point') -> bool:
#
# class Point:
# 	def __init__(self, x: int, y: int):
# 		self.x = x
# 		self.y = y


class Solution:
    def countShips(self, sea: "Sea", topRight: "Point", bottomLeft: "Point") -> int:
        def dfs(topRight, bottomLeft):
            x1, y1 = bottomLeft.x, bottomLeft.y
            x2, y2 = topRight.x, topRight.y
            if x1 > x2 or y1 > y2:
                return 0
            if not sea.hasShips(topRight, bottomLeft):
                return 0
            if x1 == x2 and y1 == y2:
                return 1
            midx = (x1 + x2) >> 1
            midy = (y1 + y2) >> 1
            a = dfs(topRight, Point(midx + 1, midy + 1))
            b = dfs(Point(midx, y2), Point(x1, midy + 1))
            c = dfs(Point(midx, midy), bottomLeft)
            d = dfs(Point(x2, midy), Point(midx + 1, y1))
            return a + b + c + d

        return dfs(topRight, bottomLeft)

    def run(self):
        # Time Complexity: O(k* log V)
        # Space Complexity: O(log V)

        class Sea:
            def hasShips(self, hi: Point, lo: Point) -> bool:
                return any(
                    lo.x <= v <= hi.x and lo.y <= v <= hi.y for v in (1, 2, 3, 5)
                )

        assert self.countShips(Sea(), Point(4, 4), Point(0, 0)) == 3
        assert self.countShips(Sea(), Point(0, 0), Point(0, 0)) == 0
