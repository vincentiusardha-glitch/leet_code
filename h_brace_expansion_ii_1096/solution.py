# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1096.Brace%20Expansion%20II


class Solution:
    def braceExpansionII(self, expression: str) -> list[str]:
        def dfs(exp):
            j = exp.find("}")
            if j == -1:
                s.add(exp)
                return
            i = exp.rfind("{", 0, j)
            a, c = exp[:i], exp[j + 1 :]
            for b in exp[i + 1 : j].split(","):
                dfs(a + b + c)

        s = set()
        dfs(expression)
        return sorted(s)

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n*2^n)

        assert self.braceExpansionII("{a,b}{c,{d,e}}") == [
            "ac",
            "ad",
            "ae",
            "bc",
            "bd",
            "be",
        ]
        assert self.braceExpansionII("{{a,z},a{b,c},{ab,z}}") == ["a", "ab", "ac", "z"]
