# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2336.Smallest%20Number%20in%20Infinite%20Set
from sortedcontainers import SortedSet


class SmallestInfiniteSet:
    def __init__(self):
        self.s = SortedSet(range(1, 1001))

    def popSmallest(self) -> int:
        x = self.s[0]
        self.s.remove(x)
        return x

    def addBack(self, num: int) -> None:
        self.s.add(num)


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = SmallestInfiniteSet()
        obj.addBack(2)
        assert obj.popSmallest() == 1
        assert obj.popSmallest() == 2
        assert obj.popSmallest() == 3
        obj.addBack(1)
        assert obj.popSmallest() == 1
        assert obj.popSmallest() == 4
        assert obj.popSmallest() == 5
