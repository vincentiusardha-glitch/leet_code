# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0467.Unique%20Substrings%20in%20Wraparound%20String
from collections import defaultdict


class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        f = defaultdict(int)
        k = 0
        for i, c in enumerate(s):
            if i and (ord(c) - ord(s[i - 1])) % 26 == 1:
                k += 1
            else:
                k = 1
            f[c] = max(f[c], k)
        return sum(f.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findSubstringInWraproundString('a') == 1
        assert self.findSubstringInWraproundString('cac') == 2
        assert self.findSubstringInWraproundString('zab') == 6
