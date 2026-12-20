# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0155.Min%20Stack
from math import inf


class MinStack:
    def __init__(self):
        self.stk1 = []
        self.stk2 = [inf]

    def push(self, val: int) -> None:
        self.stk1.append(val)
        self.stk2.append(min(val, self.stk2[-1]))

    def pop(self) -> None:
        self.stk1.pop()
        self.stk2.pop()

    def top(self) -> int:
        return self.stk1[-1]

    def getMin(self) -> int:
        return self.stk2[-1]


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(n)

        obj = MinStack()
        obj.push(-2)
        obj.push(0)
        obj.push(-3)
        assert obj.getMin() == -3
        obj.pop()
        assert obj.top() == 0
        assert obj.getMin() == -2
