from collections import Counter
from functools import cache


class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        @cache
        def match(i: int, j: int, size: int) -> bool:
            a, b = s1[i : i + size], s2[j : j + size]
            if a == b:
                return True
            if Counter(a) != Counter(b):
                return False
            for k in range(1, size):
                if match(i, j, k) and match(i + k, j + k, size - k):
                    return True
                if match(i, j + size - k, k) and match(i + k, j, size - k):
                    return True
            return False

        return match(0, 0, len(s1))

    def run(self):
        # Time Complexity: O(n^4)
        # Space Complexity: O(n^3)

        assert self.isScramble("great", "rgeat") == True
        assert self.isScramble("abcde", "caebd") == False
        assert self.isScramble("abc", "bca") == True
