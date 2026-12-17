from heapq import heappush, heappop, heapify
from collections import OrderedDict


class MaxStack:
    def __init__(self):
        self.live = OrderedDict()
        self.heap = []
        self.serial = 0

    def push(self, x: int) -> None:
        self.serial += 1
        self.live[self.serial] = x
        heappush(self.heap, (-x, -self.serial))

    def top(self) -> int:
        return next(reversed(self.live.values()))

    def pop(self) -> int:
        return self.live.popitem()[1]

    def peekMax(self) -> int:
        while -self.heap[0][1] not in self.live:
            heappop(self.heap)
        return -self.heap[0][0]

    def popMax(self) -> int:
        value = self.peekMax()
        _, key = heappop(self.heap)
        del self.live[-key]
        return value


class Solution:
    def run(self):
        # Time Complexity: O(log n amortized per update or maximum query, O(1) top)
        # Space Complexity: O(n for n pushes)
        s = MaxStack()
        for x in [5, 1, 5]:
            s.push(x)
        assert s.popMax() == 5
        assert s.top() == 1
        assert s.pop() == 1
        assert s.peekMax() == 5
        assert s.popMax() == 5
