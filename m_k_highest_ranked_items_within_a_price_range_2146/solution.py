# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2146.K%20Highest%20Ranked%20Items%20Within%20a%20Price%20Range
from collections import deque
from itertools import pairwise


class Solution:
    def highestRankedKItems(
        self, grid: list[list[int]], pricing: list[int], start: list[int], k: int
    ) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        row, col = start
        low, high = pricing
        q = deque([(row, col)])
        pq = []
        if low <= grid[row][col] <= high:
            pq.append((0, grid[row][col], row, col))
        grid[row][col] = 0
        dirs = (-1, 0, 1, 0, -1)
        step = 0
        while q:
            step += 1
            for _ in range(len(q)):
                x, y = q.popleft()
                for a, b in pairwise(dirs):
                    nx, ny = x + a, y + b
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] > 0:
                        if low <= grid[nx][ny] <= high:
                            pq.append((step, grid[nx][ny], nx, ny))
                        grid[nx][ny] = 0
                        q.append((nx, ny))
        pq.sort()
        return [list(x[2:]) for x in pq[:k]]

    def run(self):
        # Time Complexity: O(mnlog(mn))
        # Space Complexity: O(mn)

        assert self.highestRankedKItems([[1, 2, 0, 1], [1, 3, 0, 1], [0, 2, 5, 1]], [2, 5], [0, 0], 3) == [[0, 1], [1, 1], [2, 1]]
        assert self.highestRankedKItems([[1, 2, 0, 1], [1, 3, 3, 1], [0, 2, 5, 1]], [2, 3], [2, 3], 2) == [[2, 1], [1, 2]]
        assert self.highestRankedKItems([[1, 1, 1], [0, 0, 1], [2, 3, 4]], [2, 3], [0, 0], 3) == [[2, 1], [2, 0]]
