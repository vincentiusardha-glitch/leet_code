class Solution:
    def numDistinctIslands2(self, grid: list[list[int]]) -> int:
        land = {
            (i, j) for i, row in enumerate(grid) for j, val in enumerate(row) if val
        }
        shapes = set()
        while land:
            stack = [land.pop()]
            points = []
            while stack:
                x, y = stack.pop()
                points.append((x, y))
                for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if p in land:
                        land.remove(p)
                        stack.append(p)
            variants = []
            for swap in (False, True):
                for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    coords = sorted(
                        (a * y, b * x) if swap else (a * x, b * y) for x, y in points
                    )
                    i, j = coords[0]
                    variants.append(tuple((x - i, y - j) for x, y in coords))
            shapes.add(min(variants))
        return len(shapes)

    def run(self):
        # Time Complexity: O(mn log(mn+1))
        # Space Complexity: O(mn)

        assert self.numDistinctIslands2([[1, 1, 0, 1], [0, 0, 0, 1]]) == 1
        assert self.numDistinctIslands2([[1, 0, 1, 1]]) == 2
        assert self.numDistinctIslands2([[0]]) == 0
