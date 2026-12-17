class SummaryRanges:
    def __init__(self):
        self.seen = set()

    def addNum(self, value: int) -> None:
        self.seen.add(value)

    def getIntervals(self) -> list[list[int]]:
        result = []
        for x in sorted(self.seen):
            if result and x == result[-1][1] + 1:
                result[-1][1] = x
            else:
                result.append([x, x])
        return result


class Solution:
    def run(self):
        # Time Complexity: O(1) expected per add, O(n log n) per query
        # Space Complexity: O(n)
        stream = SummaryRanges()
        assert stream.getIntervals() == []
        stream.addNum(1)
        stream.addNum(3)
        before = stream.getIntervals()
        stream.addNum(2)
        stream.addNum(2)
        assert before == [[1, 1], [3, 3]]
        assert stream.getIntervals() == [[1, 3]]
