# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2034.Stock%20Price%20Fluctuation
from sortedcontainers import SortedList


class StockPrice:
    def __init__(self):
        self.d = {}
        self.ls = SortedList()
        self.last = 0

    def update(self, timestamp: int, price: int) -> None:
        if timestamp in self.d:
            self.ls.remove(self.d[timestamp])
        self.d[timestamp] = price
        self.ls.add(price)
        self.last = max(self.last, timestamp)

    def current(self) -> int:
        return self.d[self.last]

    def maximum(self) -> int:
        return self.ls[-1]

    def minimum(self) -> int:
        return self.ls[0]


class Solution:

    def run(self):
        # Time Complexity: O(log(n)) amortized per update, O(1) per lookup)
        # Space Complexity: O(n)

        obj = StockPrice()
        obj.update(1, 10)
        obj.update(2, 5)
        assert obj.current() == 5
        assert obj.maximum() == 10
        obj.update(1, 3)
        assert obj.maximum() == 5
        obj.update(4, 2)
        assert obj.minimum() == 2
