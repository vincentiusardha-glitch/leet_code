# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3111.Minimum%20Rectangles%20to%20Cover%20Points


class Solution:
    def minRectanglesToCoverPoints(self, points: list[list[int]], w: int) -> int:
        points.sort()
        ans, x1 = 0, -1
        for x, _ in points:
            if x > x1:
                ans += 1
                x1 = x + w
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minRectanglesToCoverPoints([[2, 1], [1, 0], [1, 4], [1, 8], [3, 5], [4, 6]], 1) == 2
        assert self.minRectanglesToCoverPoints([[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6]], 2) == 3
        assert self.minRectanglesToCoverPoints([[2, 3], [1, 2]], 0) == 2
