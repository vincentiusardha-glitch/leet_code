# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3508.Implement%20Router
from collections import defaultdict, deque
from bisect import bisect_left


class Router:

    def __init__(self, memoryLimit: int):
        self.lim = memoryLimit
        self.vis = set()
        self.q = deque()
        self.idx = defaultdict(int)
        self.d = defaultdict(list)

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        x = self.f(source, destination, timestamp)
        if x in self.vis:
            return False
        self.vis.add(x)
        if len(self.q) >= self.lim:
            self.forwardPacket()
        self.q.append((source, destination, timestamp))
        self.d[destination].append(timestamp)
        return True

    def forwardPacket(self) -> list[int]:
        if not self.q:
            return []
        s, d, t = self.q.popleft()
        self.vis.remove(self.f(s, d, t))
        self.idx[d] += 1
        return [s, d, t]

    def f(self, a: int, b: int, c: int) -> tuple:
        return (a, b, c)

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        ls = self.d[destination]
        k = self.idx[destination]
        i = bisect_left(ls, startTime, k)
        j = bisect_left(ls, endTime + 1, k)
        return j - i


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = Router(3)
        assert obj.addPacket(1, 4, 90) == True
        assert obj.addPacket(2, 5, 90) == True
        assert obj.addPacket(1, 4, 90) == False
        assert obj.addPacket(3, 5, 95) == True
        assert obj.addPacket(4, 5, 105) == True
        assert obj.forwardPacket() == [2, 5, 90]
        assert obj.addPacket(5, 2, 110) == True
        assert obj.getCount(5, 100, 110) == 1
