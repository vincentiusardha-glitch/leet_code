# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0990.Satisfiability%20of%20Equality%20Equations


class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        p = list(range(26))
        for e in equations:
            a, b = ord(e[0]) - ord('a'), ord(e[-1]) - ord('a')
            if e[1] == '=':
                p[find(a)] = find(b)
        for e in equations:
            a, b = ord(e[0]) - ord('a'), ord(e[-1]) - ord('a')
            if e[1] == '!' and find(a) == find(b):
                return False
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert not self.equationsPossible(["a==b","b!=a"])
        assert self.equationsPossible(["b==a","a==b"])
