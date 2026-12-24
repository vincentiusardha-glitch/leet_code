# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2486.Append%20Characters%20to%20String%20to%20Make%20Subsequence


class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        n, j = len(t), 0
        for c in s:
            if j < n and c == t[j]:
                j += 1
        return n - j

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1)

        assert self.appendCharacters('coaching', 'coding') == 4
        assert self.appendCharacters('abcde', 'a') == 0
        assert self.appendCharacters('z', 'abcde') == 5
