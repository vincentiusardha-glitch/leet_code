# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2734.Lexicographically%20Smallest%20String%20After%20Substring%20Operation


class Solution:
    def smallestString(self, s: str) -> str:
        n = len(s)
        i = 0
        while i < n and s[i] == "a":
            i += 1
        if i == n:
            return s[:-1] + "z"
        j = i
        while j < n and s[j] != "a":
            j += 1
        return s[:i] + "".join(chr(ord(c) - 1) for c in s[i:j]) + s[j:]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.smallestString('cbabc') == 'baabc'
        assert self.smallestString('aa') == 'az'
        assert self.smallestString('acbbc') == 'abaab'
        assert self.smallestString('leetcode') == 'kddsbncd'
