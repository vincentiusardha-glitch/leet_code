# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3588.Find%20Maximum%20Area%20of%20a%20Triangle
from math import inf


class Solution:
    def maxArea(self, coords: list[list[int]]) -> int:
        def calc() -> int:
            mn, mx = inf, 0
            f = {}
            g = {}
            for x, y in coords:
                mn = min(mn, x)
                mx = max(mx, x)
                if x in f:
                    f[x] = min(f[x], y)
                    g[x] = max(g[x], y)
                else:
                    f[x] = g[x] = y
            ans = 0
            for x, y in f.items():
                d = g[x] - y
                ans = max(ans, d * max(mx - x, x - mn))
            return ans

        ans = calc()
        for c in coords:
            c[0], c[1] = c[1], c[0]
        ans = max(ans, calc())
        return ans if ans else -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxArea([[1, 1], [1, 2], [3, 2], [3, 3]]) == 2
        assert self.maxArea([[1, 1], [2, 2], [3, 3]]) == -1
