class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        self.m, self.n = len(matrix), len(matrix[0])
        self.values = [[0] * self.n for _ in range(self.m)]
        self.tree = [[0] * (self.n + 1) for _ in range(self.m + 1)]
        for i, row in enumerate(matrix):
            for j, x in enumerate(row):
                self.update(i, j, x)

    def update(self, row: int, col: int, val: int) -> None:
        delta = val - self.values[row][col]
        self.values[row][col] = val
        # Fenwick tree indices start at one in both dimensions.
        i = row + 1
        while i <= self.m:
            j = col + 1
            while j <= self.n:
                self.tree[i][j] += delta
                j += j & -j
            i += i & -i

    def _prefix(self, rows: int, cols: int) -> int:
        total = 0
        while rows:
            j = cols
            while j:
                total += self.tree[rows][j]
                j -= j & -j
            rows -= rows & -rows
        return total

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (
            self._prefix(row2 + 1, col2 + 1)
            - self._prefix(row1, col2 + 1)
            - self._prefix(row2 + 1, col1)
            + self._prefix(row1, col1)
        )


class Solution:
    def run(self):
        # Time Complexity: O(log(m+1) * log(n+1)) per operation, mn operations to build
        # Space Complexity: O(m * n)
        matrix = NumMatrix([[1, 2], [3, 4]])
        before = matrix.sumRegion(0, 0, 1, 1)
        matrix.update(0, 1, -1)
        assert before == 10
        assert matrix.sumRegion(0, 0, 1, 1) == 7
        assert matrix.sumRegion(0, 1, 1, 1) == 3
        assert matrix.sumRegion(1, 1, 1, 1) == 4
