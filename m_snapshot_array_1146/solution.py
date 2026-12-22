# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1146.Snapshot%20Array
from math import inf
from bisect import bisect_left


class SnapshotArray:

    def __init__(self, length: int):
        self.arr = [[] for _ in range(length)]
        self.i = 0

    def set(self, index: int, val: int) -> None:
        self.arr[index].append((self.i, val))

    def snap(self) -> int:
        self.i += 1
        return self.i - 1

    def get(self, index: int, snap_id: int) -> int:
        i = bisect_left(self.arr[index], (snap_id, inf)) - 1
        return 0 if i < 0 else self.arr[index][i][1]


class Solution:

    def run(self):
        # Time Complexity: O(log(q+1))
        # Space Complexity: O(n+q)

        obj = SnapshotArray(3)
        obj.set(0, 5)
        assert obj.snap() == 0
        obj.set(0, 6)
        assert obj.get(0, 0) == 5
