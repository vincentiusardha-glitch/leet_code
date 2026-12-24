# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2749.Minimum%20Operations%20to%20Make%20the%20Integer%20Zero
from itertools import count


class Solution:
    def makeTheIntegerZero(self, num1: int, num2: int) -> int:
        for k in count(1):
            x = num1 - k * num2
            if x < 0:
                break
            if x.bit_count() <= k <= x:
                return k
        return -1

    def run(self):
        # Time Complexity: O(logx)
        # Space Complexity: O(1)

        assert self.makeTheIntegerZero(3, -2) == 3
        assert self.makeTheIntegerZero(5, 7) == -1
