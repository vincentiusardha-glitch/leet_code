# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1447.Simplified%20Fractions
from math import gcd


class Solution:
    def simplifiedFractions(self, n: int) -> list[str]:
        return [
            f'{i}/{j}'
            for i in range(1, n)
            for j in range(i + 1, n + 1)
            if gcd(i, j) == 1
        ]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.simplifiedFractions(2) == ['1/2']
        assert self.simplifiedFractions(3) == ['1/2', '1/3', '2/3']
        assert self.simplifiedFractions(4) == ['1/2', '1/3', '1/4', '2/3', '3/4']
