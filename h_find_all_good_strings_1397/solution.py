from collections import defaultdict
from functools import cache


class Solution:
    def findGoodStrings(self, n: int, s1: str, s2: str, evil: str) -> int:
        # Keep only the suffix that could still grow into the forbidden word.
        @cache
        def transition(j: int, c: str) -> int:
            word = evil[:j] + c
            while not evil.startswith(word):
                word = word[1:]
            return len(word)

        states = {(0, True, True): 1}
        for low, high in zip(s1, s2):
            nxt = defaultdict(int)
            for (j, left, right), v in states.items():
                for code in range(
                    ord(low if left else "a"), ord(high if right else "z") + 1
                ):
                    c = chr(code)
                    k = transition(j, c)
                    if k < len(evil):
                        key = k, left and c == low, right and c == high
                        nxt[key] = (nxt[key] + v) % 1000000007
            states = nxt
        return sum(states.values()) % 1000000007

    def run(self):
        # Time Complexity: O(n*m+m^3)
        # Space Complexity: O(m)

        assert self.findGoodStrings(2, "aa", "da", "b") == 51
        assert self.findGoodStrings(8, "leetcode", "leetgoes", "leet") == 0
        assert self.findGoodStrings(2, "gx", "gz", "x") == 2
