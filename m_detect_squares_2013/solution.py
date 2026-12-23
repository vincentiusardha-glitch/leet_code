# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2013.Detect%20Squares
from collections import Counter, defaultdict


class DetectSquares:
    def __init__(self):
        self.cnt = defaultdict(Counter)

    def add(self, point: list[int]) -> None:
        x, y = point
        self.cnt[x][y] += 1

    def count(self, point: list[int]) -> int:
        x1, y1 = point
        if x1 not in self.cnt:
            return 0
        ans = 0
        for x2 in self.cnt.keys():
            if x2 != x1:
                d = x2 - x1
                ans += self.cnt[x2][y1] * self.cnt[x1][y1 + d] * self.cnt[x2][y1 + d]
                ans += self.cnt[x2][y1] * self.cnt[x1][y1 - d] * self.cnt[x2][y1 - d]
        return ans


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = DetectSquares()
        obj.add([3, 10])
        obj.add([11, 2])
        obj.add([3, 2])
        assert obj.count([11, 10]) == 1
        assert obj.count([14, 8]) == 0
        obj.add([11, 2])
        assert obj.count([11, 10]) == 2
