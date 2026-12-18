# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1206.Design%20Skiplist
import random


class Node:
    __slots__ = ["val", "next", "count"]

    def __init__(self, val: int, level: int):
        self.val = val
        self.count = 1
        self.next = [None] * level


class Skiplist:
    max_level = 32
    p = 0.25

    def __init__(self):
        self.head = Node(-1, self.max_level)
        self.level = 0

    def search(self, target: int) -> bool:
        curr = self.head
        for i in range(self.level - 1, -1, -1):
            curr = self.find_closest(curr, i, target)
            if curr.next[i] and curr.next[i].val == target:
                return True
        return False

    def _predecessors(self, num: int) -> list[Node]:
        path = [self.head] * self.max_level
        curr = self.head
        for i in reversed(range(self.level)):
            curr = self.find_closest(curr, i, num)
            path[i] = curr
        return path

    def add(self, num: int) -> None:
        path = self._predecessors(num)
        node = path[0].next[0]
        # Equal values share one tower so erasing a copy preserves upper levels.
        if node and node.val == num:
            node.count += 1
            return
        level = self.random_level()
        self.level = max(self.level, level)
        node = Node(num, level)
        for i in range(level):
            node.next[i] = path[i].next[i]
            path[i].next[i] = node

    def erase(self, num: int) -> bool:
        path = self._predecessors(num)
        node = path[0].next[0]
        if not node or node.val != num:
            return False
        node.count -= 1
        if not node.count:
            for i, successor in enumerate(node.next):
                path[i].next[i] = successor
            while self.level and self.head.next[self.level - 1] is None:
                self.level -= 1
        return True

    def find_closest(self, curr: Node, level: int, target: int) -> Node:
        while curr.next[level] and curr.next[level].val < target:
            curr = curr.next[level]
        return curr

    def random_level(self) -> int:
        level = 1
        while level < self.max_level and random.random() < self.p:
            level += 1
        return level


class Solution:

    def run(self):
        # Time Complexity: O(log(d + 1)) expected per operation for d distinct values
        # Space Complexity: O(d) expected

        obj = Skiplist()
        obj.add(1)
        obj.add(2)
        obj.add(3)
        assert obj.search(0) is False
        obj.add(4)
        assert obj.search(1) is True
        assert obj.erase(0) is False
        assert obj.erase(1) is True
        assert obj.search(1) is False
        assert Skiplist().search(5) is False

        repeated = Skiplist()
        for _ in range(10000):
            repeated.add(1)
        for _ in range(9999):
            assert repeated.erase(1)
            assert not repeated.search(2)
        assert repeated.search(1)
        assert repeated.erase(1)
        assert not repeated.search(1)
        assert not repeated.erase(1)
