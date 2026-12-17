class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        remaining = set()
        for i, row in enumerate(grid):
            for j, c in enumerate(row):
                if c == 1:
                    start = (i, j)
                elif c != -1:
                    remaining.add((i, j))

        def walk(i: int, j: int) -> int:
            if grid[i][j] == 2:
                return int(not remaining)
            count = 0
            for p in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if p in remaining:
                    remaining.remove(p)
                    count += walk(*p)
                    remaining.add(p)
            return count

        return walk(*start)

    def run(self):
        # Time Complexity: O(3^V for V open cells)
        # Space Complexity: O(V)

        assert self.uniquePathsIII([[1, 0, 2]]) == 1
        assert self.uniquePathsIII([[1, 0], [0, 2]]) == 0
        assert self.uniquePathsIII([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]) == 2
