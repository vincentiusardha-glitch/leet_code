from collections import Counter, defaultdict, deque


class MyCalendarThree:
    def __init__(self):
        self.delta = Counter()

    def book(self, startTime: int, endTime: int) -> int:
        self.delta[startTime] += 1
        self.delta[endTime] -= 1
        active = peak = 0
        for t in sorted(self.delta):
            active += self.delta[t]
            peak = max(peak, active)
        return peak


class Solution:
    def run(self):
        # Time Complexity: O(n log n per booking)
        # Space Complexity: O(n)
        calendar = MyCalendarThree()
        assert calendar.book(10, 20) == 1
        assert calendar.book(20, 30) == 1
        assert calendar.book(15, 25) == 2
        assert calendar.book(16, 18) == 3
