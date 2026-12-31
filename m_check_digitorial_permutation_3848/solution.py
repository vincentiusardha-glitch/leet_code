# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3848.Check%20Digitorial%20Permutation
from functools import cache


@cache
def f(x: int) -> int:
    if x < 2:
        return 1
    return x * f(x - 1)


class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        x, y = 0, n
        while y:
            x += f(y % 10)
            y //= 10
        return sorted(str(x)) == sorted(str(n))

    def run(self):
        # Time Complexity: O(d·log(d))
        # Space Complexity: O(d)

        assert self.isDigitorialPermutation(145) == True
        assert self.isDigitorialPermutation(10) == False
