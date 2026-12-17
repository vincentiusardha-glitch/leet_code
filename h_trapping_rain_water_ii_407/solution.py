from heapq import heappop, heappush, heapify


class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])
        seen = {
            (i, j)
            for i in range(m)
            for j in range(n)
            if i in (0, m - 1) or j in (0, n - 1)
        }
        queue = [(heightMap[i][j], i, j) for i, j in seen]
        heapify(queue)
        water = 0
        while queue:
            level, i, j = heappop(queue)
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < m and 0 <= y < n and (x, y) not in seen:
                    seen.add((x, y))
                    h = heightMap[x][y]
                    water += max(0, level - h)
                    heappush(queue, (max(h, level), x, y))
        return water

    def run(self):
        # Time Complexity: O(mn log(mn+1))
        # Space Complexity: O(mn)

        assert self.trapRainWater([[3, 3, 3], [3, 1, 3], [3, 3, 3]]) == 2
        assert self.trapRainWater([[1, 0, 1]]) == 0
        assert (
            self.trapRainWater(
                [[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]
            )
            == 4
        )
