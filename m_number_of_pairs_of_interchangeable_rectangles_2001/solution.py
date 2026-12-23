# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2001.Number%20of%20Pairs%20of%20Interchangeable%20Rectangles
from math import gcd
from collections import Counter


class Solution:
    def interchangeableRectangles(self, rectangles: list[list[int]]) -> int:
        ans = 0
        cnt = Counter()
        for w, h in rectangles:
            g = gcd(w, h)
            w, h = w // g, h // g
            ans += cnt[(w, h)]
            cnt[(w, h)] += 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(n)

        assert self.interchangeableRectangles([[4, 8], [3, 6], [10, 20], [15, 30]]) == 6
        assert self.interchangeableRectangles([[4, 5], [7, 8]]) == 0
