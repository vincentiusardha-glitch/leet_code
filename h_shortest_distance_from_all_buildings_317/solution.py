from collections import Counter, defaultdict, deque


class Solution:
    def shortestDistance(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dist = [[0] * n for _ in grid]
        reach = [[0] * n for _ in grid]
        count = 0
        for i, row in enumerate(grid):
            for j, value in enumerate(row):
                if value != 1:
                    continue
                queue = deque([(i, j, 0)])
                while queue:
                    x, y, d = queue.popleft()
                    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if (
                            0 <= a < m
                            and 0 <= b < n
                            and grid[a][b] == 0
                            and reach[a][b] == count
                        ):
                            reach[a][b] += 1
                            dist[a][b] += d + 1
                            queue.append((a, b, d + 1))
                count += 1
        return min(
            (dist[i][j] for i in range(m) for j in range(n) if reach[i][j] == count),
            default=-1,
        )

    def run(self):
        # Time Complexity: O(buildings * rows * columns)
        # Space Complexity: O(rows * columns)

        assert self.shortestDistance([[1, 0, 1]]) == 2
        assert self.shortestDistance([[1, 2, 0]]) == -1
        assert (
            self.shortestDistance([[1, 0, 2, 0, 1], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0]])
            == 7
        )
