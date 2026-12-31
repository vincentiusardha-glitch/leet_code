# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3885.Design%20Event%20Manager
from sortedcontainers import SortedList


class EventManager:

    def __init__(self, events: list[list[int]]):
        self.sl = SortedList()
        self.d = {}
        for eventId, priority in events:
            self.sl.add((-priority, eventId))
            self.d[eventId] = priority

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        old_priority = self.d[eventId]
        self.sl.remove((-old_priority, eventId))
        self.sl.add((-newPriority, eventId))
        self.d[eventId] = newPriority

    def pollHighest(self) -> int:
        if not self.sl:
            return -1
        eventId = self.sl.pop(0)[1]
        self.d.pop(eventId)
        return eventId


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = EventManager([[5, 7], [2, 7], [9, 4]])
        assert obj.pollHighest() == 2
        obj.updatePriority(9, 7)
        assert obj.pollHighest() == 5
        assert obj.pollHighest() == 9
