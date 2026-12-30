# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3408.Design%20Task%20Manager
from sortedcontainers import SortedList


class TaskManager:
    def __init__(self, tasks: list[list[int]]):
        self.d = {}
        self.st = SortedList()
        for task in tasks:
            self.add(*task)

    def add(self, userId: int, taskId: int, priority: int) -> None:
        self.d[taskId] = (userId, priority)
        self.st.add((-priority, -taskId))

    def edit(self, taskId: int, newPriority: int) -> None:
        userId, priority = self.d[taskId]
        self.st.discard((-priority, -taskId))
        self.d[taskId] = (userId, newPriority)
        self.st.add((-newPriority, -taskId))

    def rmv(self, taskId: int) -> None:
        _, priority = self.d[taskId]
        self.d.pop(taskId)
        self.st.remove((-priority, -taskId))

    def execTop(self) -> int:
        if not self.st:
            return -1
        taskId = -self.st.pop(0)[1]
        userId, _ = self.d[taskId]
        self.d.pop(taskId)
        return userId


class Solution:

    def run(self):
        # Time Complexity: O(log(m))
        # Space Complexity: O(n+m)

        obj = TaskManager([[1, 101, 10], [2, 102, 20], [3, 103, 15]])
        obj.add(4, 104, 5)
        obj.edit(102, 8)
        assert obj.execTop() == 3
        obj.rmv(101)
        obj.add(5, 105, 15)
        assert obj.execTop() == 5
