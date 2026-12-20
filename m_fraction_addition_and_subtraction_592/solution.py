# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0592.Fraction%20Addition%20and%20Subtraction
from math import gcd


class Solution:
    def fractionAddition(self, expression: str) -> str:
        x, y = 0, 6 * 7 * 8 * 9 * 10
        if expression[0].isdigit():
            expression = '+' + expression
        i, n = 0, len(expression)
        while i < n:
            sign = -1 if expression[i] == '-' else 1
            i += 1
            j = i
            while j < n and expression[j] not in '+-':
                j += 1
            s = expression[i:j]
            a, b = s.split('/')
            x += sign * int(a) * y // int(b)
            i = j
        z = gcd(x, y)
        x //= z
        y //= z
        return f'{x}/{y}'

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.fractionAddition('-1/2+1/2') == '0/1'
        assert self.fractionAddition('-1/2+1/2+1/3') == '1/3'
        assert self.fractionAddition('1/3-1/2') == '-1/6'
