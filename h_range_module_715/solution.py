from bisect import bisect_left, bisect_right


class RangeModule:
    def __init__(self):
        self.ends = []

    def _change(self, left: int, right: int, cover: bool) -> None:
        i = bisect_left(self.ends, left)
        j = bisect_right(self.ends, right)
        # Odd prefix length means the sweep is inside a covered interval.
        self.ends[i:j] = ([left] if i % 2 != cover else []) + (
            [right] if j % 2 != cover else []
        )

    def addRange(self, left: int, right: int) -> None:
        self._change(left, right, True)

    def removeRange(self, left: int, right: int) -> None:
        self._change(left, right, False)

    def queryRange(self, left: int, right: int) -> bool:
        i = bisect_right(self.ends, left)
        return i % 2 == 1 and self.ends[i] >= right


class Solution:
    def run(self):
        # Time Complexity: O(n per change, O(log(n+1)) per query)
        # Space Complexity: O(n for n endpoints)
        r = RangeModule()
        r.addRange(10, 20)
        r.removeRange(14, 16)
        assert r.queryRange(10, 14)
        assert not r.queryRange(13, 17)
        r.addRange(14, 16)
        assert r.queryRange(10, 20)
        assert r.queryRange(20, 21) == False
