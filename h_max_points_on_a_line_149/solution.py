from collections import Counter
from math import gcd


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        best = 1
        for i, (x, y) in enumerate(points):
            slopes = Counter()
            for a, b in points[i + 1 :]:
                dx, dy = a - x, b - y
                scale = gcd(dx, dy)
                if dx < 0 or (dx == 0 and dy < 0):
                    scale = -scale
                key = (dx // scale, dy // scale)
                slopes[key] += 1
                best = max(best, 1 + slopes[key])
        return best

    def run(self):
        # Time Complexity: O(n^2 log C) for coordinate range C
        # Space Complexity: O(n)

        assert self.maxPoints([[0, 0], [-1, -1], [2, 2]]) == 3
        assert self.maxPoints([[0, 0], [1, 0], [0, 1]]) == 2
        assert self.maxPoints([[1, 2], [1, 3], [1, 0]]) == 3
        assert self.maxPoints([[0, 1]]) == 1
