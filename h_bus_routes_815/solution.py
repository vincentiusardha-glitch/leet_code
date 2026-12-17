from collections import Counter, defaultdict, deque


class Solution:
    def numBusesToDestination(
        self, routes: list[list[int]], source: int, target: int
    ) -> int:
        buses = defaultdict(list)
        for i, route in enumerate(routes):
            for stop in route:
                buses[stop].append(i)
        queue = deque([(source, 0)])
        used = set()
        while queue:
            stop, count = queue.popleft()
            if stop == target:
                return count
            for bus in buses.pop(stop, []):
                if bus in used:
                    continue
                used.add(bus)
                queue.extend((x, count + 1) for x in routes[bus])
        return -1

    def run(self):
        # Time Complexity: O(S for S stop entries)
        # Space Complexity: O(S)

        assert self.numBusesToDestination([[1, 2, 7], [3, 6, 7]], 1, 6) == 2
        assert self.numBusesToDestination([[1, 2], [3, 4]], 1, 4) == -1
        assert self.numBusesToDestination([[1]], 2, 2) == 0
