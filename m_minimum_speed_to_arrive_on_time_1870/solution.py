# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1870.Minimum%20Speed%20to%20Arrive%20on%20Time
from math import ceil
from bisect import bisect_left


class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:
        def check(v: int) -> bool:
            s = 0
            for i, d in enumerate(dist):
                t = d / v
                s += t if i == len(dist) - 1 else ceil(t)
            return s <= hour

        if len(dist) > ceil(hour):
            return -1
        r = 10**7 + 1
        ans = bisect_left(range(1, r), True, key=check) + 1
        return -1 if ans == r else ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.minSpeedOnTime([1, 3, 2], 6) == 1
        assert self.minSpeedOnTime([1, 3, 2], 2.7) == 3
        assert self.minSpeedOnTime([1, 3, 2], 1.9) == -1
