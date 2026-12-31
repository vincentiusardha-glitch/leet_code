# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4071.Minimum%20Rotations%20to%20Dial%20a%20Number%20II
from itertools import pairwise


class Solution:
    def minRotations(self, n: int, s: str) -> int:
        def dist(a: str, b: str) -> int:
            d = abs(ord(a) - ord(b))
            return min(d, 10 - d)

        total = sum(dist(a, b) for a, b in pairwise(s))

        first = s[0]
        last = s[-1]
        to_first = dist("0", first)
        ans = total + dist("0", last)

        for pre, cur in pairwise(s):
            ans = min(ans, total - dist(pre, cur) + to_first + dist(pre, last))

        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minRotations(4, '1502') == 9
        assert self.minRotations(4, '2916') == 12
        assert self.minRotations(4, '4219') == 6
