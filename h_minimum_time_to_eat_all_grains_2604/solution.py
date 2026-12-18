# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2604.Minimum%20Time%20to%20Eat%20All%20Grains
from bisect import bisect_left


class Solution:
    def minimumTime(self, hens: list[int], grains: list[int]) -> int:
        def check(t):
            j = 0
            for x in hens:
                if j == m:
                    return True
                y = grains[j]
                if y <= x:
                    d = x - y
                    if d > t:
                        return False
                    while j < m and grains[j] <= x:
                        j += 1
                    while j < m and min(d, grains[j] - x) + grains[j] - y <= t:
                        j += 1
                else:
                    while j < m and grains[j] - x <= t:
                        j += 1
            return j == m

        hens.sort()
        grains.sort()
        m = len(grains)
        r = abs(hens[0] - grains[0]) + grains[-1] - grains[0] + 1
        return bisect_left(range(r), True, key=check)

    def run(self):
        # Time Complexity: O(n log V)
        # Space Complexity: O(n)

        assert self.minimumTime([3, 6, 7], [2, 4, 7, 9]) == 2
        assert self.minimumTime([4, 6, 109, 111, 213, 215], [5, 110, 214]) == 1
