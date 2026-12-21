# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0939.Minimum%20Area%20Rectangle
from math import inf
from collections import defaultdict


class Solution:
    def minAreaRect(self, points: list[list[int]]) -> int:
        d = defaultdict(list)
        for x, y in points:
            d[x].append(y)
        pos = {}
        ans = inf
        for x in sorted(d):
            ys = d[x]
            ys.sort()
            n = len(ys)
            for i, y1 in enumerate(ys):
                for y2 in ys[i + 1 :]:
                    if (y1, y2) in pos:
                        ans = min(ans, (x - pos[(y1, y2)]) * (y2 - y1))
                    pos[(y1, y2)] = x
        return 0 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.minAreaRect([[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]) == 4
        assert self.minAreaRect([[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]) == 2
