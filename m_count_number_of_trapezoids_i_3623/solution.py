# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3623.Count%20Number%20of%20Trapezoids%20I
from collections import Counter


class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        mod = 10**9 + 7
        cnt = Counter(p[1] for p in points)
        ans = s = 0
        for v in cnt.values():
            t = v * (v - 1) // 2
            ans = (ans + s * t) % mod
            s += t
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countTrapezoids([[1, 0], [2, 0], [3, 0], [2, 2], [3, 2]]) == 3
        assert self.countTrapezoids([[0, 0], [1, 0], [0, 1], [2, 1]]) == 1
