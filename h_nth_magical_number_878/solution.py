from math import lcm


class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        common = lcm(a, b)
        lo, hi = 1, n * min(a, b)
        while lo < hi:
            mid = (lo + hi) // 2
            if mid // a + mid // b - mid // common >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo % 1000000007

    def run(self):
        # Time Complexity: O(log(n * min(a,b)) + log(max(a,b)))
        # Space Complexity: O(1)

        assert self.nthMagicalNumber(4, 2, 3) == 6
        assert self.nthMagicalNumber(3, 4, 4) == 12
        assert self.nthMagicalNumber(1, 2, 3) == 2
