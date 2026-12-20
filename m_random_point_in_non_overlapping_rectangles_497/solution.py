# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0497.Random%20Point%20in%20Non-overlapping%20Rectangles
import random
from bisect import bisect_left


class RandomizedSolution:
    def __init__(self, rects: list[list[int]]):
        self.rects = rects
        self.s = [0] * len(rects)
        for i, (x1, y1, x2, y2) in enumerate(rects):
            self.s[i] = self.s[i - 1] + (x2 - x1 + 1) * (y2 - y1 + 1)

    def pick(self) -> list[int]:
        v = random.randint(1, self.s[-1])
        idx = bisect_left(self.s, v)
        x1, y1, x2, y2 = self.rects[idx]
        return [random.randint(x1, x2), random.randint(y1, y2)]


class Solution:

    def run(self):
        # Time Complexity: O(n) initialization, O(log n) per pick
        # Space Complexity: O(n)

        obj = RandomizedSolution([[1,1,1,1]])
        assert list(obj.pick()) == [1,1]
