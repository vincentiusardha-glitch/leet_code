# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1190.Reverse%20Substrings%20Between%20Each%20Pair%20of%20Parentheses


class Solution:
    def reverseParentheses(self, s: str) -> str:
        stk = []
        for c in s:
            if c == ")":
                t = []
                while stk[-1] != "(":
                    t.append(stk.pop())
                stk.pop()
                stk.extend(t)
            else:
                stk.append(c)
        return "".join(stk)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.reverseParentheses('(abcd)') == 'dcba'
        assert self.reverseParentheses('(u(love)i)') == 'iloveu'
        assert self.reverseParentheses('(ed(et(oc))el)') == 'leetcode'
