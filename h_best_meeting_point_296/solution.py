class Solution:
    def minTotalDistance(self, grid: list[list[int]]) -> int:
        rows = [i for i, row in enumerate(grid) for home in row if home]
        cols = [j for j in range(len(grid[0])) for row in grid if row[j]]

        def distance(axis: list[int]) -> int:
            median = axis[len(axis) // 2]
            return sum(abs(x - median) for x in axis)

        return distance(rows) + distance(cols)

    def run(self):
        # Time Complexity: O(m * n)
        # Space Complexity: O(number of homes)

        assert (
            self.minTotalDistance([[1, 0, 0, 0, 1], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0]])
            == 6
        )
        assert self.minTotalDistance([[1, 1]]) == 1
