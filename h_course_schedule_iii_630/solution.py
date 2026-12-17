from heapq import heappush, heappop, heapify


class Solution:
    def scheduleCourse(self, courses: list[list[int]]) -> int:
        taken = []
        days = 0
        for duration, end in sorted(courses, key=lambda c: c[1]):
            days += duration
            heappush(taken, -duration)
            if days > end:
                days += heappop(taken)
        return len(taken)

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.scheduleCourse([[5, 5], [2, 6], [3, 6]]) == 2
        assert self.scheduleCourse([[3, 2]]) == 0
        assert (
            self.scheduleCourse([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]])
            == 3
        )
