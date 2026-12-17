from functools import cache
from math import isqrt


class Solution:
    def numSquarefulPerms(self, nums: list[int]) -> int:
        a = sorted(nums)
        n = len(a)

        @cache
        def count(mask: int, last: int) -> int:
            if mask == (1 << n) - 1:
                return 1
            total = 0
            for i, x in enumerate(a):
                if mask >> i & 1:
                    continue
                # Use equal copies in index order to count each arrangement once.
                if i and x == a[i - 1] and not mask >> (i - 1) & 1:
                    continue
                if last >= 0 and isqrt(a[last] + x) ** 2 != a[last] + x:
                    continue
                total += count(mask | (1 << i), i)
            return total

        return count(0, -1)

    def run(self):
        # Time Complexity: O(n^2 * 2^n)
        # Space Complexity: O(n * 2^n)

        assert self.numSquarefulPerms([1, 17, 8]) == 2
        assert self.numSquarefulPerms([2, 2, 2]) == 1
        assert self.numSquarefulPerms([1, 2]) == 0
        assert self.numSquarefulPerms([0, 0]) == 1
