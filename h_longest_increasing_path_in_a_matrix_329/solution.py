class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        def larger(i: int, j: int):
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and matrix[x][y] > matrix[i][j]:
                    yield x, y

        degree = [[0] * n for _ in matrix]
        for i in range(m):
            for j in range(n):
                for x, y in larger(i, j):
                    degree[x][y] += 1
        level = [(i, j) for i in range(m) for j in range(n) if not degree[i][j]]
        length = 0
        while level:
            length += 1
            following = []
            for i, j in level:
                for x, y in larger(i, j):
                    degree[x][y] -= 1
                    if not degree[x][y]:
                        following.append((x, y))
            level = following
        return length

    def run(self):
        # Time Complexity: O(m * n)
        # Space Complexity: O(m * n)

        assert self.longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4
        assert self.longestIncreasingPath([[1, 1]]) == 1
        assert self.longestIncreasingPath([[1], [2], [3]]) == 3
