# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2102.Sequentially%20Ordinal%20Rank%20Tracker
from sortedcontainers import SortedList


class SORTracker:
    def __init__(self):
        self.sl = SortedList()
        self.i = -1

    def add(self, name: str, score: int) -> None:
        self.sl.add((-score, name))

    def get(self) -> str:
        self.i += 1
        return self.sl[self.i][1]


class Solution:

    def run(self):
        # Time Complexity: O(q log q)
        # Space Complexity: O(q)

        obj = SORTracker()
        obj.add("bradford", 2)
        obj.add("branford", 3)
        assert obj.get() == "branford"
        obj.add("alps", 2)
        assert obj.get() == "alps"
        obj.add("orland", 2)
        assert obj.get() == "bradford"
        obj.add("orlando", 3)
        assert obj.get() == "bradford"
        obj.add("alpine", 2)
        assert obj.get() == "bradford"
        assert obj.get() == "orland"

        obj = SORTracker()
        obj.add("solo", 1)
        assert obj.get() == "solo"
