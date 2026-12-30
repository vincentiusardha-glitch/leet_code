# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3296.Minimum%20Number%20of%20Seconds%20to%20Make%20Mountain%20Height%20Zero
from math import sqrt
from bisect import bisect_left


class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: list[int]) -> int:
        def check(t: int) -> bool:
            h = 0
            for wt in workerTimes:
                h += int(sqrt(2 * t / wt + 1 / 4) - 1 / 2)
            return h >= mountainHeight

        return bisect_left(range(10**16), True, key=check)

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.minNumberOfSeconds(4, [2, 1, 1]) == 3
        assert self.minNumberOfSeconds(10, [3, 2, 2, 4]) == 12
        assert self.minNumberOfSeconds(5, [1]) == 15
