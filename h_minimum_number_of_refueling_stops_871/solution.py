from heapq import heappush, heappop, heapify


class Solution:
    def minRefuelStops(
        self, target: int, startFuel: int, stations: list[list[int]]
    ) -> int:
        reach = startFuel
        available = []
        i = count = 0
        while reach < target:
            while i < len(stations) and stations[i][0] <= reach:
                heappush(available, -stations[i][1])
                i += 1
            if not available:
                return -1
            reach -= heappop(available)
            count += 1
        return count

    def run(self):
        # Time Complexity: O(n log(n+1))
        # Space Complexity: O(n)

        assert (
            self.minRefuelStops(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]) == 2
        )
        assert self.minRefuelStops(100, 1, [[10, 100]]) == -1
        assert self.minRefuelStops(1, 1, []) == 0
