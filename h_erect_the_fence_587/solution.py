class Solution:
    def outerTrees(self, trees: list[list[int]]) -> list[list[int]]:
        points = sorted(trees)

        def chain(order: list[list[int]]) -> list[list[int]]:
            hull = []
            for x, y in order:
                while len(hull) >= 2:
                    a, b = hull[-2]
                    c, d = hull[-1]
                    if (c - a) * (y - b) >= (d - b) * (x - a):
                        break
                    hull.pop()
                hull.append([x, y])
            return hull

        boundary = {tuple(p) for p in chain(points) + chain(points[::-1])}
        return [list(p) for p in sorted(boundary)]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.outerTrees([[0, 0], [2, 0], [1, 1], [2, 2], [0, 2]]) == [
            [0, 0],
            [0, 2],
            [2, 0],
            [2, 2],
        ]
        assert self.outerTrees([[1, 1], [2, 2], [3, 3]]) == [[1, 1], [2, 2], [3, 3]]
        assert self.outerTrees([[0, 0], [1, 0], [2, 0], [1, 1]]) == [
            [0, 0],
            [1, 0],
            [1, 1],
            [2, 0],
        ]
