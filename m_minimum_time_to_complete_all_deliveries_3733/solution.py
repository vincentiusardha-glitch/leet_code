# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3733.Minimum%20Time%20to%20Complete%20All%20Deliveries
from math import lcm


class Solution:
    def minimumTime(self, d: list[int], r: list[int]) -> int:
        period = lcm(*r)
        lo, hi = 0, 2 * sum(d)
        while lo < hi:
            t = (lo + hi) // 2
            if t - t // period >= sum(d) and all(t - t // y >= x for x, y in zip(d, r)):
                hi = t
            else:
                lo = t + 1
        return lo

    def run(self):
        # Time Complexity: O(log(sum(d)))
        # Space Complexity: O(1)

        assert self.minimumTime([3, 1], [2, 3]) == 5
        assert self.minimumTime([1, 3], [2, 2]) == 7
        assert self.minimumTime([2, 1], [3, 4]) == 3
