# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0241.Different%20Ways%20to%20Add%20Parentheses
from functools import cache


class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        @cache
        def dfs(exp):
            if exp.isdigit():
                return [int(exp)]
            ans = []
            for i, c in enumerate(exp):
                if c in '-+*':
                    left, right = dfs(exp[:i]), dfs(exp[i + 1 :])
                    for a in left:
                        for b in right:
                            if c == '-':
                                ans.append(a - b)
                            elif c == '+':
                                ans.append(a + b)
                            else:
                                ans.append(a * b)
            return ans

        return dfs(expression)

    def run(self):
        # Time Complexity: O(n*4^n)
        # Space Complexity: O(4^n)

        assert sorted(self.diffWaysToCompute('2-1-1')) == sorted([0, 2])
        assert sorted(self.diffWaysToCompute('2*3-4*5')) == sorted([-34, -14, -10, -10, 10])
