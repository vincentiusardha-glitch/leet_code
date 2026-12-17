from dataclasses import dataclass


@dataclass
class Interval:
    start: int
    end: int


class Solution:
    def employeeFreeTime(self, schedule: list[list[Interval]]) -> list[Interval]:
        busy = sorted((s.start, s.end) for row in schedule for s in row)
        end = busy[0][1]
        free = []
        for a, b in busy:
            if a > end:
                free.append(Interval(end, a))
            end = max(end, b)
        return free

    def run(self):
        # Time Complexity: O(N log N for N intervals)
        # Space Complexity: O(N)

        assert self.employeeFreeTime(
            [[Interval(1, 2), Interval(4, 6)], [Interval(2, 3)]]
        ) == [Interval(3, 4)]
        assert self.employeeFreeTime([[Interval(1, 2)], [Interval(2, 3)]]) == []
