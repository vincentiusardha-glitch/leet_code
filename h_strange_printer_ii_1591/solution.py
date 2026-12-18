from collections import Counter, defaultdict


class Solution:
    def isPrintable(self, targetGrid: list[list[int]]) -> bool:
        boxes = {}
        for i, row in enumerate(targetGrid):
            for j, c in enumerate(row):
                a, b, x, y = boxes.get(c, (i, j, i, j))
                boxes[c] = min(a, i), min(b, j), max(x, i), max(y, j)
        edges = defaultdict(set)
        degree = Counter()
        for c, (a, b, x, y) in boxes.items():
            for i in range(a, x + 1):
                for j in range(b, y + 1):
                    other = targetGrid[i][j]
                    if other != c and other not in edges[c]:
                        edges[c].add(other)
                        degree[other] += 1
        stack = [c for c in boxes if not degree[c]]
        while stack:
            for other in edges[stack.pop()]:
                degree[other] -= 1
                if not degree[other]:
                    stack.append(other)
        return not any(degree.values())

    def run(self):
        # Time Complexity: O(c*m*n)
        # Space Complexity: O(c^2)

        assert (
            self.isPrintable([[1, 1, 1, 1], [1, 2, 2, 1], [1, 2, 2, 1], [1, 1, 1, 1]])
            is True
        )
        assert (
            self.isPrintable([[1, 1, 1, 1], [1, 1, 3, 3], [1, 1, 3, 4], [5, 5, 1, 4]])
            is True
        )
        assert self.isPrintable([[1, 2, 1], [2, 1, 2], [1, 2, 1]]) is False
