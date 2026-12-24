# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2250.Count%20Number%20of%20Rectangles%20Containing%20Each%20Point
from collections import defaultdict
from bisect import bisect_left


class Solution:
    def countRectangles(
        self, rectangles: list[list[int]], points: list[list[int]]
    ) -> list[int]:
        d = defaultdict(list)
        for x, y in rectangles:
            d[y].append(x)
        for y in d.keys():
            d[y].sort()
        ans = []
        for x, y in points:
            cnt = 0
            for h in range(y, 101):
                xs = d[h]
                cnt += len(xs) - bisect_left(xs, x)
            ans.append(cnt)
        return ans

    def run(self):
        # Time Complexity: O(n*log(n)+100*q*log(n+1))
        # Space Complexity: O(n+q)

        assert self.countRectangles([[1, 2], [2, 3], [2, 5]], [[2, 1], [1, 4]]) == [2, 1]
        assert self.countRectangles([[1, 1], [2, 2], [3, 3]], [[1, 3], [1, 1]]) == [1, 3]
