# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3138.Minimum%20Length%20of%20Anagram%20Concatenation
from collections import Counter


class Solution:
    def minAnagramLength(self, s: str) -> int:
        def check(k: int) -> bool:
            for i in range(0, n, k):
                cnt1 = Counter(s[i : i + k])
                for c, v in cnt.items():
                    if cnt1[c] * (n // k) != v:
                        return False
            return True

        cnt = Counter(s)
        n = len(s)
        for i in range(1, n + 1):
            if n % i == 0 and check(i):
                return i

    def run(self):
        # Time Complexity: O(n*A)
        # Space Complexity: O(|Sigma|)

        assert self.minAnagramLength('abba') == 2
        assert self.minAnagramLength('cdef') == 4
        assert self.minAnagramLength('abcbcacabbaccba') == 3
