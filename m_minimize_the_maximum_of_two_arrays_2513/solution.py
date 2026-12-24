# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2513.Minimize%20the%20Maximum%20of%20Two%20Arrays
from math import lcm
from bisect import bisect_left


class Solution:
    def minimizeSet(
        self, divisor1: int, divisor2: int, uniqueCnt1: int, uniqueCnt2: int
    ) -> int:
        def f(x):
            cnt1 = x // divisor1 * (divisor1 - 1) + x % divisor1
            cnt2 = x // divisor2 * (divisor2 - 1) + x % divisor2
            cnt = x // divisor * (divisor - 1) + x % divisor
            return (
                cnt1 >= uniqueCnt1
                and cnt2 >= uniqueCnt2
                and cnt >= uniqueCnt1 + uniqueCnt2
            )

        divisor = lcm(divisor1, divisor2)
        return bisect_left(range(10**10), True, key=f)

    def run(self):
        # Time Complexity: O(log(M)*log(d))
        # Space Complexity: O(1)

        assert self.minimizeSet(2, 7, 1, 3) == 4
        assert self.minimizeSet(3, 5, 2, 1) == 3
        assert self.minimizeSet(2, 4, 8, 2) == 15
