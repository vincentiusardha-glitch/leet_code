# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0402.Remove%20K%20Digits


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stk = []
        remain = len(num) - k
        for c in num:
            while k and stk and stk[-1] > c:
                stk.pop()
                k -= 1
            stk.append(c)
        return ''.join(stk[:remain]).lstrip('0') or '0'

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.removeKdigits('1432219', 3) == '1219'
        assert self.removeKdigits('10200', 1) == '200'
        assert self.removeKdigits('10', 2) == '0'
