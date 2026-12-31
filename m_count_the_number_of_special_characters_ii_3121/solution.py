# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3121.Count%20the%20Number%20of%20Special%20Characters%20II
from string import ascii_lowercase, ascii_uppercase


class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        first, last = {}, {}
        for i, c in enumerate(word):
            if c not in first:
                first[c] = i
            last[c] = i
        return sum(
            a in last and b in first and last[a] < first[b]
            for a, b in zip(ascii_lowercase, ascii_uppercase)
        )

    def run(self):
        # Time Complexity: O(n+|Sigma|)
        # Space Complexity: O(|Sigma|)

        assert self.numberOfSpecialChars('aaAbcBC') == 3
        assert self.numberOfSpecialChars('abc') == 0
        assert self.numberOfSpecialChars('AbBCab') == 0
