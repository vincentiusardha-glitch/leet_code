# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0150.Evaluate%20Reverse%20Polish%20Notation


import operator


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        opt = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }
        s = []
        for token in tokens:
            if token in opt:
                s.append(int(opt[token](s.pop(-2), s.pop(-1))))
            else:
                s.append(int(token))
        return s[0]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.evalRPN(['2', '1', '+', '3', '*']) == 9
        assert self.evalRPN(['4', '13', '5', '/', '+']) == 6
        assert self.evalRPN(['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+']) == 22
