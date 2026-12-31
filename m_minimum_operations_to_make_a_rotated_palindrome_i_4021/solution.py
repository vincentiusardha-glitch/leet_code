# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4021.Minimum%20Operations%20to%20Make%20a%20Rotated%20Palindrome%20I
from math import inf


class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        ans = inf
        for k in range(n):
            t = k
            i, j = 0, n - 1
            while i < j:
                x = ord(s[(i + k) % n]) - ord('a')
                y = ord(s[(j + k) % n]) - ord('a')
                d = abs(x - y)
                t += min(d, 26 - d)
                i, j = i + 1, j - 1
            ans = min(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(1)

        assert self.minOperations('abc') == 2
        assert self.minOperations('yb') == 3
