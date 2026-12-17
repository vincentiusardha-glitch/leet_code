from heapq import heappop, heappush, heapify


class Solution:
    def findMaximizedCapital(
        self, k: int, w: int, profits: list[int], capital: list[int]
    ) -> int:
        projects = sorted(zip(capital, profits))
        available = []
        i = 0
        for _ in range(k):
            while i < len(projects) and projects[i][0] <= w:
                heappush(available, -projects[i][1])
                i += 1
            if not available:
                break
            w -= heappop(available)
        return w

    def run(self):
        # Time Complexity: O((n+k) log(n+1))
        # Space Complexity: O(n)

        assert self.findMaximizedCapital(2, 0, [1, 2, 3], [0, 1, 1]) == 4
        assert self.findMaximizedCapital(1, 0, [5], [1]) == 0
        assert self.findMaximizedCapital(3, 0, [1, 2, 3], [0, 1, 2]) == 6
