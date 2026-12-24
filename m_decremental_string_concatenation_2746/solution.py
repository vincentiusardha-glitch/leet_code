# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2746.Decremental%20String%20Concatenation
from functools import cache


class Solution:
    def minimizeConcatenatedLength(self, words: list[str]) -> int:
        @cache
        def dfs(i: int, a: str, b: str) -> int:
            if i >= len(words):
                return 0
            s = words[i]
            x = dfs(i + 1, a, s[-1]) - int(s[0] == b)
            y = dfs(i + 1, s[0], b) - int(s[-1] == a)
            return len(s) + min(x, y)

        return len(words[0]) + dfs(1, words[0][0], words[0][-1])

    def run(self):
        # Time Complexity: O(n*C^2)
        # Space Complexity: O(n*C^2)

        assert self.minimizeConcatenatedLength(['aa', 'ab', 'bc']) == 4
        assert self.minimizeConcatenatedLength(['ab', 'b']) == 2
        assert self.minimizeConcatenatedLength(['aaa', 'c', 'aba']) == 6
