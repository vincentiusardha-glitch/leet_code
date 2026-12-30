# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3499.Maximize%20Active%20Section%20with%20Trade%20I
from math import inf


class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        n = len(s)
        ans = i = 0
        pre, mx = -inf, 0
        while i < n:
            j = i + 1
            while j < n and s[j] == s[i]:
                j += 1
            cur = j - i
            if s[i] == "1":
                ans += cur
            else:
                mx = max(mx, pre + cur)
                pre = cur
            i = j
        ans += mx
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxActiveSectionsAfterTrade('01') == 1
        assert self.maxActiveSectionsAfterTrade('0100') == 4
        assert self.maxActiveSectionsAfterTrade('1000100') == 7
        assert self.maxActiveSectionsAfterTrade('01010') == 4
