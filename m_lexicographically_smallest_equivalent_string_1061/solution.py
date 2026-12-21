# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1061.Lexicographically%20Smallest%20Equivalent%20String


class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        p = list(range(26))
        for a, b in zip(s1, s2):
            x, y = ord(a) - ord("a"), ord(b) - ord("a")
            px, py = find(x), find(y)
            if px < py:
                p[py] = px
            else:
                p[px] = py
        return "".join(chr(find(ord(c) - ord("a")) + ord("a")) for c in baseStr)

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(m)

        assert self.smallestEquivalentString('parker', 'morris', 'parser') == 'makkek'
        assert self.smallestEquivalentString('hello', 'world', 'hold') == 'hdld'
        assert self.smallestEquivalentString('leetcode', 'programs', 'sourcecode') == 'aauaaaaada'
