# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1610.Maximum%20Number%20of%20Visible%20Points
from math import atan2, pi
from bisect import bisect_right


class Solution:
    def visiblePoints(
        self, points: list[list[int]], angle: int, location: list[int]
    ) -> int:
        v = []
        x, y = location
        same = 0
        for xi, yi in points:
            if xi == x and yi == y:
                same += 1
            else:
                v.append(atan2(yi - y, xi - x))
        v.sort()
        n = len(v)
        v += [deg + 2 * pi for deg in v]
        t = angle * pi / 180
        mx = max((bisect_right(v, v[i] + t) - i for i in range(n)), default=0)
        return mx + same

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.visiblePoints([[2, 1], [2, 2], [3, 3]], 90, [1, 1]) == 3
        assert self.visiblePoints([[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1]) == 4
        assert self.visiblePoints([[1, 0], [2, 1]], 13, [1, 1]) == 1
