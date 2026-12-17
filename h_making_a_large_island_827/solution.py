class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        labels = [row[:] for row in grid]
        sizes = [0, 0]

        def neighbors(i: int, j: int):
            for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= a < n and 0 <= b < n:
                    yield a, b

        for i in range(n):
            for j in range(n):
                if labels[i][j] != 1:
                    continue
                tag = len(sizes)
                sizes.append(0)
                labels[i][j] = tag
                stack = [(i, j)]
                while stack:
                    sizes[tag] += 1
                    for x, y in neighbors(*stack.pop()):
                        if labels[x][y] == 1:
                            labels[x][y] = tag
                            stack.append((x, y))
        best = max(sizes)
        for i in range(n):
            for j in range(n):
                if not labels[i][j]:
                    groups = {labels[x][y] for x, y in neighbors(i, j)}
                    best = max(best, 1 + sum(sizes[t] for t in groups))
        return best

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.largestIsland([[1, 0], [0, 1]]) == 3
        assert self.largestIsland([[1, 1], [1, 1]]) == 4
        assert self.largestIsland([[0]]) == 1
