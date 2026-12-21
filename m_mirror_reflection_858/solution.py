# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0858.Mirror%20Reflection
from math import gcd


class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        g = gcd(p, q)
        p = (p // g) % 2
        q = (q // g) % 2
        if p == 1 and q == 1:
            return 1
        return 0 if p == 1 else 2

    def run(self):
        # Time Complexity: O(log(min(p,q)))
        # Space Complexity: O(1)

        assert self.mirrorReflection(2, 1) == 2
        assert self.mirrorReflection(3, 1) == 1
