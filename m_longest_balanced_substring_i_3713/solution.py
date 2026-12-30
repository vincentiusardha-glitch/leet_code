# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3713.Longest%20Balanced%20Substring%20I
from collections import Counter


class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            cnt = Counter()
            mx = v = 0
            for j in range(i, n):
                cnt[s[j]] += 1
                mx = max(mx, cnt[s[j]])
                if cnt[s[j]] == 1:
                    v += 1
                if mx * v == j - i + 1:
                    ans = max(ans, j - i + 1)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(|Sigma|)

        assert self.longestBalanced('abbac') == 4
        assert self.longestBalanced('zzabccy') == 4
        assert self.longestBalanced('aba') == 2
