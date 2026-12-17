from functools import cache


class Solution:
    def strangePrinter(self, s: str) -> int:
        @cache
        def turns(i: int, j: int) -> int:
            if i > j:
                return 0
            best = 1 + turns(i + 1, j)
            for k in range(i + 1, j + 1):
                if s[i] == s[k]:
                    best = min(best, turns(i + 1, k - 1) + turns(k, j))
            return best

        return turns(0, len(s) - 1)

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.strangePrinter("aba") == 2
        assert self.strangePrinter("aaabbb") == 2
        assert self.strangePrinter("aaaa") == 1
