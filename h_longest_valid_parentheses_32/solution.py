class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        best = 0
        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
            else:
                stack.pop()
                if stack:
                    best = max(best, i - stack[-1])
                else:
                    stack.append(i)
        return best

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestValidParentheses(")()())") == 4
        assert self.longestValidParentheses("(()") == 2
        assert self.longestValidParentheses("") == 0
