from functools import cache


class Solution:
    def kSimilarity(self, s1: str, s2: str) -> int:
        @cache
        def solve(s: str) -> int:
            if s == s2:
                return 0
            i = next(i for i, c in enumerate(s) if c != s2[i])
            best = len(s)
            for j in range(i + 1, len(s)):
                if s[j] == s2[i] and s[j] != s2[j]:
                    nxt = s[:i] + s[j] + s[i + 1 : j] + s[i] + s[j + 1 :]
                    best = min(best, 1 + solve(nxt))
                    if s[i] == s2[j]:
                        break
            return best

        return solve(s1)

    def run(self):
        # Time Complexity: O(n^2 * n! worst case)
        # Space Complexity: O(n * n!)

        assert self.kSimilarity("ab", "ba") == 1
        assert self.kSimilarity("abc", "bca") == 2
        assert self.kSimilarity("aaa", "aaa") == 0
