# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0729.My%20Calendar%20I
from sortedcontainers import SortedDict


class MyCalendar:
    def __init__(self):
        self.sd = SortedDict()

    def book(self, start: int, end: int) -> bool:
        idx = self.sd.bisect_right(start)
        if idx < len(self.sd) and self.sd.values()[idx] < end:
            return False
        self.sd[end] = start
        return True


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = MyCalendar()
        assert obj.book(10, 20) == True
        assert obj.book(15, 25) == False
        assert obj.book(20, 30) == True
