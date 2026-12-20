# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0003.Longest%20Substring%20Without%20Repeating%20Characters
from collections import Counter


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cnt = Counter()
        ans = l = 0
        for r, c in enumerate(s):
            cnt[c] += 1
            while cnt[c] > 1:
                cnt[s[l]] -= 1
                l += 1
            ans = max(ans, r - l + 1)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.lengthOfLongestSubstring('abcabcbb') == 3
        assert self.lengthOfLongestSubstring('bbbbb') == 1
        assert self.lengthOfLongestSubstring('pwwkew') == 3
