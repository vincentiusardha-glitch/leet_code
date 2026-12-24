# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2825.Make%20String%20a%20Subsequence%20Using%20Cyclic%20Increments


class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        i = 0
        for c in str1:
            d = "a" if c == "z" else chr(ord(c) + 1)
            if i < len(str2) and str2[i] in (c, d):
                i += 1
        return i == len(str2)

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1)

        assert self.canMakeSubsequence('abc', 'ad') == True
        assert self.canMakeSubsequence('zc', 'ad') == True
        assert self.canMakeSubsequence('ab', 'd') == False
