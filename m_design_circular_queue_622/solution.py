# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0622.Design%20Circular%20Queue


class MyCircularQueue:
    def __init__(self, k: int):
        self.q = [0] * k
        self.size = 0
        self.capacity = k
        self.front = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.q[(self.front + self.size) % self.capacity] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.q[self.front]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.q[(self.front + self.size - 1) % self.capacity]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(k)

        obj = MyCircularQueue(3)
        assert obj.enQueue(1) == True
        assert obj.enQueue(2) == True
        assert obj.enQueue(3) == True
        assert obj.enQueue(4) == False
        assert obj.Rear() == 3
        assert obj.isFull() == True
        assert obj.deQueue() == True
        assert obj.enQueue(4) == True
        assert obj.Rear() == 4
