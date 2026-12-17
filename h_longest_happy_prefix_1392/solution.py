# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1392.Longest%20Happy%20Prefix


class Solution:
    def longestPrefix(self, s: str) -> str:
        prefix = [0] * len(s)
        for i in range(1, len(s)):
            j = prefix[i - 1]
            while j and s[i] != s[j]:
                j = prefix[j - 1]
            prefix[i] = j + (s[i] == s[j])
        return s[: prefix[-1]]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestPrefix("level") == "l"
        assert self.longestPrefix("ababab") == "abab"
