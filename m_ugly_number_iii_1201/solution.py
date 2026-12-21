# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1201.Ugly%20Number%20III
from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, b, c)
        l, r = 1, 2 * 10**9
        while l < r:
            mid = (l + r) >> 1
            if (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // bc
                - mid // ac
                + mid // abc
                >= n
            ):
                r = mid
            else:
                l = mid + 1
        return l

    def run(self):
        # Time Complexity: O(log(M))
        # Space Complexity: O(1)

        assert self.nthUglyNumber(3, 2, 3, 5) == 4
        assert self.nthUglyNumber(4, 2, 3, 4) == 6
        assert self.nthUglyNumber(5, 2, 11, 13) == 10
