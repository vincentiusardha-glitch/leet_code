# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0973.K%20Closest%20Points%20to%20Origin
from math import hypot


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        points.sort(key=lambda p: hypot(p[0], p[1]))
        return points[:k]

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert sorted(self.kClosest([[1, 3], [-2, 2]], 1)) == sorted([[-2, 2]])
        assert sorted(self.kClosest([[3, 3], [5, -1], [-2, 4]], 2)) == sorted([[3, 3], [-2, 4]])
