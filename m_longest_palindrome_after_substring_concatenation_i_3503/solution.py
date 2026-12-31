# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3503.Longest%20Palindrome%20After%20Substring%20Concatenation%20I


class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        def expand(s: str, g: list[int], l: int, r: int):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                g[l] = max(g[l], r - l + 1)
                l, r = l - 1, r + 1

        def calc(s: str) -> list[int]:
            n = len(s)
            g = [0] * n
            for i in range(n):
                expand(s, g, i, i)
                expand(s, g, i, i + 1)
            return g

        m, n = len(s), len(t)
        t = t[::-1]
        g1, g2 = calc(s), calc(t)
        ans = max(*g1, *g2)
        f = [[0] * (n + 1) for _ in range(m + 1)]
        for i, a in enumerate(s, 1):
            for j, b in enumerate(t, 1):
                if a == b:
                    f[i][j] = f[i - 1][j - 1] + 1
                    ans = max(ans, f[i][j] * 2 + (0 if i >= m else g1[i]))
                    ans = max(ans, f[i][j] * 2 + (0 if j >= n else g2[j]))
        return ans

    def run(self):
        # Time Complexity: O(m(m+n))
        # Space Complexity: O(mn)

        assert self.longestPalindrome('a', 'a') == 2
        assert self.longestPalindrome('abc', 'def') == 1
        assert self.longestPalindrome('b', 'aaaa') == 4
        assert self.longestPalindrome('abcde', 'ecdba') == 5
