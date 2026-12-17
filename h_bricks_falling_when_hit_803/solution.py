class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        a, b = self.find(x), self.find(y)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


class Solution:
    def hitBricks(self, grid: list[list[int]], hits: list[list[int]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        board = [row[:] for row in grid]
        for i, j in hits:
            board[i][j] -= 1
        roof = m * n
        groups = UnionFind(roof + 1)

        def connect(i: int, j: int) -> None:
            cell = i * n + j
            if i == 0:
                groups.union(cell, roof)
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < m and 0 <= y < n and board[x][y] == 1:
                    groups.union(cell, x * n + y)

        for i in range(m):
            for j in range(n):
                if board[i][j] == 1:
                    connect(i, j)
        result = []
        for i, j in reversed(hits):
            before = groups.size[groups.find(roof)]
            board[i][j] += 1
            if board[i][j] == 1:
                connect(i, j)
            result.append(max(0, groups.size[groups.find(roof)] - before - 1))
        return result[::-1]

    def run(self):
        # Time Complexity: O((mn + h) alpha(mn))
        # Space Complexity: O(mn)

        assert self.hitBricks([[1, 0, 0, 0], [1, 1, 1, 0]], [[1, 0]]) == [2]
        assert self.hitBricks([[1, 0]], [[0, 1]]) == [0]
        assert self.hitBricks([[1], [1]], [[0, 0], [0, 0]]) == [1, 0]
