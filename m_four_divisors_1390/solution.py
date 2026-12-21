# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1390.Four%20Divisors


class Solution:
    def sumFourDivisors(self, nums: list[int]) -> int:
        def f(x: int) -> int:
            i = 2
            cnt, s = 2, x + 1
            while i <= x // i:
                if x % i == 0:
                    cnt += 1
                    s += i
                    if i * i != x:
                        cnt += 1
                        s += x // i
                i += 1
            return s if cnt == 4 else 0

        return sum(f(x) for x in nums)

    def run(self):
        # Time Complexity: O(n*sqrt(M))
        # Space Complexity: O(1)

        assert self.sumFourDivisors([21, 4, 7]) == 32
        assert self.sumFourDivisors([21, 21]) == 64
        assert self.sumFourDivisors([1, 2, 3, 4, 5]) == 0
