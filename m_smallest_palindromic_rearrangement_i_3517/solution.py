# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3517.Smallest%20Palindromic%20Rearrangement%20I
from string import ascii_lowercase
from collections import Counter


class Solution:
    def smallestPalindrome(self, s: str) -> str:
        cnt = Counter(s)
        t = []
        ch = ""
        for c in ascii_lowercase:
            v = cnt[c] // 2
            t.append(c * v)
            cnt[c] -= v * 2
            if cnt[c] == 1:
                ch = c
        ans = "".join(t)
        ans = ans + ch + ans[::-1]
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(|Sigma|)

        assert self.smallestPalindrome('z') == 'z'
        assert self.smallestPalindrome('babab') == 'abbba'
        assert self.smallestPalindrome('daccad') == 'acddca'
