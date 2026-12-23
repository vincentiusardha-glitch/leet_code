# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1930.Unique%20Length-3%20Palindromic%20Subsequences
from string import ascii_lowercase


class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        ans = 0
        for c in ascii_lowercase:
            l, r = s.find(c), s.rfind(c)
            if r - l > 1:
                ans += len(set(s[l + 1 : r]))
        return ans

    def run(self):
        # Time Complexity: O(26*n)
        # Space Complexity: O(26)

        assert self.countPalindromicSubsequence('aabca') == 3
        assert self.countPalindromicSubsequence('adc') == 0
        assert self.countPalindromicSubsequence('bbcbaba') == 4
