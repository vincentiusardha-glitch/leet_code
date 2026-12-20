# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0452.Minimum%20Number%20of%20Arrows%20to%20Burst%20Balloons
from math import inf


class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        ans, last = 0, -inf
        for a, b in sorted(points, key=lambda x: x[1]):
            if a > last:
                ans += 1
                last = b
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
        assert self.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
        assert self.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
