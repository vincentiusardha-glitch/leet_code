# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1362.Closest%20Divisors
from math import sqrt


class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        def f(x):
            for i in range(int(sqrt(x)), 0, -1):
                if x % i == 0:
                    return [i, x // i]

        a = f(num + 1)
        b = f(num + 2)
        return a if abs(a[0] - a[1]) < abs(b[0] - b[1]) else b

    def run(self):
        # Time Complexity: O(sqrt(n))
        # Space Complexity: O(1)

        assert sorted(self.closestDivisors(8)) == [3,3]
        assert sorted(self.closestDivisors(123)) == [5,25]
