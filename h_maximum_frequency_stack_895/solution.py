from collections import Counter, defaultdict, deque


class FreqStack:
    def __init__(self):
        self.freq = Counter()
        self.levels = []

    def push(self, val: int) -> None:
        self.freq[val] += 1
        level = self.freq[val]
        if level > len(self.levels):
            self.levels.append([])
        self.levels[level - 1].append(val)

    def pop(self) -> int:
        x = self.levels[-1].pop()
        if not self.levels[-1]:
            self.levels.pop()
        self.freq[x] -= 1
        if not self.freq[x]:
            del self.freq[x]
        return x


class Solution:
    def run(self):
        # Time Complexity: O(1 amortized per operation)
        # Space Complexity: O(n)
        s = FreqStack()
        for x in (5, 7, 5, 7, 4, 5):
            s.push(x)
        assert [s.pop() for _ in range(4)] == [5, 7, 5, 4]
        assert s.pop() == 7
