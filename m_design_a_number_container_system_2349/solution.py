# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2349.Design%20a%20Number%20Container%20System
from collections import defaultdict
from sortedcontainers import SortedSet


class NumberContainers:
    def __init__(self):
        self.d = {}
        self.g = defaultdict(SortedSet)

    def change(self, index: int, number: int) -> None:
        if index in self.d:
            old_number = self.d[index]
            self.g[old_number].remove(index)
        self.d[index] = number
        self.g[number].add(index)

    def find(self, number: int) -> int:
        ids = self.g[number]
        return ids[0] if ids else -1


class Solution:

    def run(self):
        # Time Complexity: O(log(n+1))
        # Space Complexity: O(n)

        obj = NumberContainers()
        assert obj.find(10) == -1
        obj.change(2, 10)
        obj.change(1, 10)
        obj.change(3, 10)
        obj.change(5, 10)
        assert obj.find(10) == 1
        obj.change(1, 20)
        assert obj.find(10) == 2
