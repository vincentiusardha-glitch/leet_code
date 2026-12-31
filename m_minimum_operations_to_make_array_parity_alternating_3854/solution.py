# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3854.Minimum%20Operations%20to%20Make%20Array%20Parity%20Alternating
from math import inf


class Solution:
    def makeParityAlternating(self, nums: list[int]) -> list[int]:
        def f(k: int) -> list[int]:
            cnt = 0
            a, b = inf, -inf
            for i, x in enumerate(nums):
                if ((x - i) & 1) != k:
                    cnt += 1
                    if x == mn:
                        x += 1
                    elif x == mx:
                        x -= 1
                a = min(a, x)
                b = max(b, x)
            return [cnt, max(1, b - a)]

        if len(nums) == 1:
            return [0, 0]

        mn, mx = min(nums), max(nums)
        return min(f(0), f(1))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.makeParityAlternating([-2, -3, 1, 4]) == [2, 6]
        assert self.makeParityAlternating([0, 2, -2]) == [1, 3]
        assert self.makeParityAlternating([7]) == [0, 0]
