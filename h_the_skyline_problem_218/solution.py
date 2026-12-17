from heapq import heappush, heappop


class Solution:
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:
        events = [(left, -height, right) for left, right, height in buildings]
        events.extend((right, 0, 0) for _, right, _ in buildings)
        active = [(0, float("inf"))]
        result = []
        for x, h, end in sorted(events):
            if h:
                heappush(active, (h, end))
            while active[0][1] <= x:
                heappop(active)
            height = -active[0][0]
            if not result or result[-1][1] != height:
                result.append([x, height])
        return result

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.getSkyline([[1, 4, 2], [2, 5, 3]]) == [[1, 2], [2, 3], [5, 0]]
        assert self.getSkyline([[0, 1, 3], [1, 2, 3]]) == [[0, 3], [2, 0]]
        assert self.getSkyline([[1, 2, 3], [1, 4, 2], [5, 6, 1]]) == [
            [1, 3],
            [2, 2],
            [4, 0],
            [5, 1],
            [6, 0],
        ]
