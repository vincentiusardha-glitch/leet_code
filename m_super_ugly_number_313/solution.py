# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0313.Super%20Ugly%20Number
from heapq import heappop, heappush


class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        q = [1]
        x = 0
        mx = (1 << 31) - 1
        for _ in range(n):
            x = heappop(q)
            for k in primes:
                if x <= mx // k:
                    heappush(q, k * x)
                if x % k == 0:
                    break
        return x

    def run(self):
        # Time Complexity: O(n*k log(n*k+1))
        # Space Complexity: O(n*k)

        assert self.nthSuperUglyNumber(12, [2, 7, 13, 19]) == 32
        assert self.nthSuperUglyNumber(1, [2, 3, 5]) == 1
