# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2457.Minimum%20Addition%20to%20Make%20Integer%20Beautiful


class Solution:
    def makeIntegerBeautiful(self, n: int, target: int) -> int:
        def f(x: int) -> int:
            y = 0
            while x:
                y += x % 10
                x //= 10
            return y

        x = 0
        while f(n + x) > target:
            y = n + x
            p = 10
            while y % 10 == 0:
                y //= 10
                p *= 10
            x = (y // 10 + 1) * p - n
        return x

    def run(self):
        # Time Complexity: O(log^2n)
        # Space Complexity: O(1)

        assert self.makeIntegerBeautiful(16, 6) == 4
        assert self.makeIntegerBeautiful(467, 6) == 33
        assert self.makeIntegerBeautiful(1, 1) == 0
