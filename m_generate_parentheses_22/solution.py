# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0022.Generate%20Parentheses


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        def dfs(l: int, r: int, t: str):
            if l > n or r > n or l < r:
                return
            if l == n and r == n:
                ans.append(t)
                return
            dfs(l + 1, r, t + "(")
            dfs(l, r + 1, t + ")")

        ans = []
        dfs(0, 0, "")
        return ans

    def run(self):
        # Time Complexity: O(n*4^n)
        # Space Complexity: O(n*4^n)

        assert sorted(self.generateParenthesis(3)) == sorted(['((()))', '(()())', '(())()', '()(())', '()()()'])
        assert sorted(self.generateParenthesis(1)) == sorted(['()'])
