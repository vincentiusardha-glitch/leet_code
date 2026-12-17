from heapq import heappop, heappush, heapify


class Solution:
    def findShortestWay(
        self, maze: list[list[int]], ball: list[int], hole: list[int]
    ) -> str:
        m, n = len(maze), len(maze[0])
        target = tuple(hole)
        queue = [(0, "", *ball)]
        seen = set()
        while queue:
            distance, path, i, j = heappop(queue)
            if (i, j) == target:
                return path
            if (i, j) in seen:
                continue
            seen.add((i, j))
            for c, dx, dy in (("d", 1, 0), ("l", 0, -1), ("r", 0, 1), ("u", -1, 0)):
                x, y = i, j
                steps = 0
                while 0 <= x + dx < m and 0 <= y + dy < n and maze[x + dx][y + dy] == 0:
                    x += dx
                    y += dy
                    steps += 1
                    if (x, y) == target:
                        break
                if steps and (x, y) not in seen:
                    heappush(queue, (distance + steps, path + c, x, y))
        return "impossible"

    def run(self):
        # Time Complexity: O(V * (max(m,n) + V log V)) including path strings for V cells
        # Space Complexity: O(V^2) including path strings

        assert self.findShortestWay([[0, 0], [0, 0]], [0, 0], [1, 1]) == "dr"
        assert self.findShortestWay([[0, 1, 0]], [0, 0], [0, 2]) == "impossible"
        assert self.findShortestWay([[0, 0, 0]], [0, 0], [0, 1]) == "r"
