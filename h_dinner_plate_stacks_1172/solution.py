# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1172.Dinner%20Plate%20Stacks
from sortedcontainers import SortedSet


class DinnerPlates:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.stacks = []
        self.not_full = SortedSet()

    def push(self, val: int) -> None:
        if not self.not_full:
            self.stacks.append([val])
            if self.capacity > 1:
                self.not_full.add(len(self.stacks) - 1)
        else:
            index = self.not_full[0]
            self.stacks[index].append(val)
            if len(self.stacks[index]) == self.capacity:
                self.not_full.discard(index)

    def pop(self) -> int:
        return self.popAtStack(len(self.stacks) - 1)

    def popAtStack(self, index: int) -> int:
        if index < 0 or index >= len(self.stacks) or not self.stacks[index]:
            return -1
        val = self.stacks[index].pop()
        if index == len(self.stacks) - 1 and not self.stacks[-1]:
            while self.stacks and not self.stacks[-1]:
                self.not_full.discard(len(self.stacks) - 1)
                self.stacks.pop()
        else:
            self.not_full.add(index)
        return val


class Solution:

    def run(self):
        # Time Complexity: O(q* log q)
        # Space Complexity: O(q)

        obj = DinnerPlates(2)
        obj.push(1)
        obj.push(2)
        obj.push(3)
        obj.push(4)
        obj.push(5)
        assert obj.popAtStack(0) == 2
        obj.push(20)
        obj.push(21)
        assert obj.popAtStack(0) == 20
        assert obj.popAtStack(2) == 21
        assert obj.pop() == 5
        assert obj.pop() == 4
        assert obj.pop() == 3
        assert obj.pop() == 1
        assert obj.pop() == -1
        assert DinnerPlates(1).pop() == -1
