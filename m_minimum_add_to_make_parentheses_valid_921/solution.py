# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0921.Minimum%20Add%20to%20Make%20Parentheses%20Valid


class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stk = []
        for c in s:
            if c == ')' and stk and stk[-1] == '(':
                stk.pop()
            else:
                stk.append(c)
        return len(stk)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minAddToMakeValid('())') == 1
        assert self.minAddToMakeValid('(((') == 3
