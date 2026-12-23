# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2187.Minimum%20Time%20to%20Complete%20Trips
from bisect import bisect_left


class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        mx = min(time) * totalTrips
        return bisect_left(
            range(mx), totalTrips, key=lambda x: sum(x // v for v in time)
        )

    def run(self):
        # Time Complexity: O(nlog(mk))
        # Space Complexity: O(1)

        assert self.minimumTime([1, 2, 3], 5) == 3
        assert self.minimumTime([2], 1) == 2
