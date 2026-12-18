# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1044.Longest%20Duplicate%20Substring


class Solution:
    def longestDupSubstring(self, s: str) -> str:
        def check(l: int) -> str:
            vis = {}
            for i in range(1, n - l + 2):
                j = i + l - 1
                t = (h[j] - h[i - 1] * p[j - i + 1]) % modulus
                for start in vis.get(t, []):
                    if s[start : start + l] == s[i - 1 : j]:
                        return s[i - 1 : j]
                vis.setdefault(t, []).append(i - 1)
            return ""

        modulus = (1 << 61) - 1
        base, n = 131, len(s)
        p = [0] * (n + 10)
        h = [0] * (n + 10)
        p[0] = 1
        for i, c in enumerate(s):
            p[i + 1] = p[i] * base % modulus
            h[i + 1] = (h[i] * base + ord(c)) % modulus
        left, right = 0, n
        ans = ""
        while left < right:
            mid = (left + right + 1) >> 1
            t = check(mid)
            if t:
                left = mid
                ans = t
            else:
                right = mid - 1
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.longestDupSubstring("banana") == "ana"
        assert self.longestDupSubstring("abcd") == ""
