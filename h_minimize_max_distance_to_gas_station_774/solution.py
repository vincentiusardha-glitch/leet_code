from math import ceil


class Solution:
    def minmaxGasDist(self, stations: list[int], k: int) -> float:
        gaps = [b - a for a, b in zip(stations, stations[1:])]
        lo, hi = 0, max(gaps)
        while hi - lo > 1e-7:
            mid = (lo + hi) / 2
            if sum(ceil(gap / mid) - 1 for gap in gaps) > k:
                lo = mid
            else:
                hi = mid
        return hi

    def run(self):
        # Time Complexity: O(n log(maxGap * 10^7))
        # Space Complexity: O(n)

        assert abs(self.minmaxGasDist([0, 10], 1) - 5) < 1e-6
        assert abs(self.minmaxGasDist([0, 10], 2) - 10 / 3) < 1e-6
