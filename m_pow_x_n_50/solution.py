# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0050.Pow%28x%2C%20n%29


class Solution:
    def myPow(self, x: float, n: int) -> float:
        def qpow(a: float, n: int) -> float:
            ans = 1
            while n:
                if n & 1:
                    ans *= a
                a *= a
                n >>= 1
            return ans

        return qpow(x, n) if n >= 0 else 1 / qpow(x, -n)

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(log(n))

        assert abs(self.myPow(2.0, 10) - 1024.0) < 1e-5
        assert abs(self.myPow(2.1, 3) - 9.261) < 1e-5
        assert abs(self.myPow(2.0, -2) - 0.25) < 1e-5
