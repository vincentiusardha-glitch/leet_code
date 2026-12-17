import random


class Solution:
    def outerTrees(self, trees: list[list[int]]) -> list[float]:
        points = [complex(x, y) for x, y in trees]
        random.Random(42).shuffle(points)
        center, radius = points[0], 0
        for i, a in enumerate(points):
            if abs(a - center) <= radius + 1e-9:
                continue
            center, radius = a, 0
            for j in range(i):
                b = points[j]
                if abs(b - center) <= radius + 1e-9:
                    continue
                center, radius = (a + b) / 2, abs(a - b) / 2
                for k in range(j):
                    c = points[k]
                    if abs(c - center) <= radius + 1e-9:
                        continue
                    # Map a and b to 0 and 1 before intersecting bisectors.
                    z = (c - a) / (b - a)
                    if not z.imag:
                        continue
                    center = a + (b - a) * complex(
                        0.5, (abs(z) ** 2 - z.real) / (2 * z.imag)
                    )
                    radius = abs(a - center)
        return [center.real, center.imag, radius]

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(1)

        assert self.outerTrees([[1, 1], [2, 2], [2, 0], [2, 4], [3, 3], [4, 2]]) == [
            2.0,
            2.0,
            2.0,
        ]
        assert self.outerTrees([[1, 2], [2, 2], [4, 2]]) == [2.5, 2.0, 1.5]
