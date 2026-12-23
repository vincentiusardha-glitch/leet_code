# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1472.Design%20Browser%20History


class BrowserHistory:
    def __init__(self, homepage: str):
        self.stk1 = []
        self.stk2 = []
        self.visit(homepage)

    def visit(self, url: str) -> None:
        self.stk1.append(url)
        self.stk2.clear()

    def back(self, steps: int) -> str:
        while steps and len(self.stk1) > 1:
            self.stk2.append(self.stk1.pop())
            steps -= 1
        return self.stk1[-1]

    def forward(self, steps: int) -> str:
        while steps and self.stk2:
            self.stk1.append(self.stk2.pop())
            steps -= 1
        return self.stk1[-1]


class Solution:

    def run(self):
        # Time Complexity: O(steps)
        # Space Complexity: O(n)

        obj = BrowserHistory('leetcode.com')
        obj.visit('google.com')
        obj.visit('facebook.com')
        obj.visit('youtube.com')
        assert obj.back(1) == 'facebook.com'
        assert obj.back(1) == 'google.com'
        assert obj.forward(1) == 'facebook.com'
        obj.visit('linkedin.com')
        assert obj.forward(2) == 'linkedin.com'
        assert obj.back(2) == 'google.com'
        assert obj.back(7) == 'leetcode.com'
