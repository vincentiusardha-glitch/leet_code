from heapq import heappush, heappop, heapify


class Solution:
    def mincostToHireWorkers(
        self, quality: list[int], wage: list[int], k: int
    ) -> float:
        workers = sorted((w / q, q) for q, w in zip(quality, wage))
        chosen = []
        total = 0
        best = float("inf")
        for rate, q in workers:
            total += q
            heappush(chosen, -q)
            if len(chosen) > k:
                total += heappop(chosen)
            if len(chosen) == k:
                best = min(best, total * rate)
        return best

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert abs(self.mincostToHireWorkers([10, 20, 5], [70, 50, 30], 2) - 105) < 1e-5
        assert abs(self.mincostToHireWorkers([3, 5], [6, 4], 1) - 4) < 1e-5
