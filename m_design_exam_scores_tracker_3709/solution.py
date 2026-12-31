# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3709.Design%20Exam%20Scores%20Tracker
from bisect import bisect_left


class ExamTracker:

    def __init__(self):
        self.times = [0]
        self.pre = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.pre.append(self.pre[-1] + score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        l = bisect_left(self.times, startTime) - 1
        r = bisect_left(self.times, endTime + 1) - 1
        return self.pre[r] - self.pre[l]


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = ExamTracker()
        obj.record(1, 98)
        assert obj.totalScore(1, 1) == 98
        obj.record(5, 99)
        assert obj.totalScore(1, 3) == 98
        assert obj.totalScore(1, 5) == 197
        assert obj.totalScore(3, 4) == 0
        assert obj.totalScore(2, 5) == 99
