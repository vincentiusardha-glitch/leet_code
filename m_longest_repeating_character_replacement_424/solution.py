# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0424.Longest%20Repeating%20Character%20Replacement
from collections import Counter


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnt = Counter()
        l = mx = 0
        for r, c in enumerate(s):
            cnt[c] += 1
            mx = max(mx, cnt[c])
            if r - l + 1 - mx > k:
                cnt[s[l]] -= 1
                l += 1
        return len(s) - l

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.characterReplacement('ABAB', 2) == 4
        assert self.characterReplacement('AABABBA', 1) == 4
