# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0299.Bulls%20and%20Cows
from collections import Counter


class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        cnt1, cnt2 = Counter(), Counter()
        x = 0
        for a, b in zip(secret, guess):
            if a == b:
                x += 1
            else:
                cnt1[a] += 1
                cnt2[b] += 1
        y = sum(min(cnt1[c], cnt2[c]) for c in cnt1)
        return f"{x}A{y}B"

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m+n)

        assert self.getHint('1807', '7810') == '1A3B'
        assert self.getHint('1123', '0111') == '1A1B'
