from heapq import heappop, heappush


class MedianFinder:
    def __init__(self):
        self.lower = []
        self.upper = []

    def addNum(self, num: int) -> None:
        heappush(self.lower, -num)
        heappush(self.upper, -heappop(self.lower))
        if len(self.upper) > len(self.lower):
            heappush(self.lower, -heappop(self.upper))

    def findMedian(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (self.upper[0] - self.lower[0]) / 2


class Solution:
    def run(self):
        # Time Complexity: O(log n) per insertion, O(1) per query
        # Space Complexity: O(n)
        pair = MedianFinder()
        triple = MedianFinder()
        negative = MedianFinder()
        for x in (2, 1):
            pair.addNum(x)
        for x in (1, 3, 2):
            triple.addNum(x)
            negative.addNum(-x)
        assert pair.findMedian() == 1.5
        assert triple.findMedian() == 2
        assert negative.findMedian() == -2
