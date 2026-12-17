from heapq import heappush, heappop, heapify


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        seen = {(0, 0)}
        queue = [(grid[0][0], 0, 0)]
        while queue:
            time, i, j = heappop(queue)
            if i == j == n - 1:
                return time
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < n and 0 <= b < n and (a, b) not in seen:
                    seen.add((a, b))
                    heappush(queue, (max(time, grid[a][b]), a, b))
        return -1

    def run(self):
        # Time Complexity: O(n^2 log(n+1))
        # Space Complexity: O(n^2)

        assert self.swimInWater([[0, 2], [1, 3]]) == 3
        assert self.swimInWater([[0]]) == 0
        assert self.swimInWater([[0, 1, 2], [5, 4, 3], [6, 7, 8]]) == 8
