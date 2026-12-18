# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2197.Replace%20Non-Coprime%20Numbers%20in%20Array
from math import gcd


class Solution:
    def replaceNonCoprimes(self, nums: list[int]) -> list[int]:
        stk = []
        for x in nums:
            stk.append(x)
            while len(stk) > 1:
                x, y = stk[-2:]
                g = gcd(x, y)
                if g == 1:
                    break
                stk.pop()
                stk[-1] = x * y // g
        return stk

    def run(self):
        # Time Complexity: O(n log V)
        # Space Complexity: O(n)

        assert self.replaceNonCoprimes([6, 4, 3, 2, 7, 6, 2]) == [12, 7, 6]
        assert self.replaceNonCoprimes([2, 2, 1, 1, 3, 3, 3]) == [2, 1, 1, 3]
