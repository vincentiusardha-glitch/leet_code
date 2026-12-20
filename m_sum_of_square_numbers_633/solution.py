# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0633.Sum%20of%20Square%20Numbers
from math import sqrt


class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, int(sqrt(c))
        while a <= b:
            s = a**2 + b**2
            if s == c:
                return True
            if s < c:
                a += 1
            else:
                b -= 1
        return False

    def run(self):
        # Time Complexity: O(sqrt(n))
        # Space Complexity: O(1)

        assert self.judgeSquareSum(5) == True
        assert self.judgeSquareSum(3) == False
