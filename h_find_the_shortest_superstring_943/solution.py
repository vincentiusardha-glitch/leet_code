from functools import cache


class Solution:
    def shortestSuperstring(self, words: list[str]) -> str:
        n = len(words)
        suffix = {}
        for i, a in enumerate(words):
            for j, b in enumerate(words):
                overlap = max(k for k in range(len(b) + 1) if a.endswith(b[:k]))
                suffix[i, j] = b[overlap:]

        @cache
        def build(mask: int, last: int) -> str:
            rest = mask ^ (1 << last)
            if not rest:
                return words[last]
            return min(
                (build(rest, j) + suffix[j, last] for j in range(n) if rest >> j & 1),
                key=len,
            )

        return min((build((1 << n) - 1, i) for i in range(n)), key=len)

    def run(self):
        # Time Complexity: O(2^n * n^3 * L + n^2 * L^2 for maximum word length L)
        # Space Complexity: O(2^n * n^2 * L)

        assert self.shortestSuperstring(["abc", "bcd"]) == "abcd"
        assert self.shortestSuperstring(["word"]) == "word"
        assert (
            self.shortestSuperstring(["catg", "ctaagt", "gcta", "ttca", "atgcatc"])
            == "gctaagttcatgcatc"
        )
