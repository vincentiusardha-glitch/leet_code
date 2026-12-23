# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1781.Sum%20of%20Beauty%20of%20All%20Substrings
from collections import Counter


class Solution:
    def beautySum(self, s: str) -> int:
        ans, n = 0, len(s)
        for i in range(n):
            cnt = Counter()
            for j in range(i, n):
                cnt[s[j]] += 1
                ans += max(cnt.values()) - min(cnt.values())
        return ans

    def run(self):
        # Time Complexity: O(n^2C)
        # Space Complexity: O(C)

        assert self.beautySum('aabcb') == 5
        assert self.beautySum('aabcbaa') == 17
