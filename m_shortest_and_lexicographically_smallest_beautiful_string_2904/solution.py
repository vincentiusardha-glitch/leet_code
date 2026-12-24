# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2904.Shortest%20and%20Lexicographically%20Smallest%20Beautiful%20String


class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        n = len(s)
        ans = ""
        for i in range(n):
            for j in range(i + k, n + 1):
                t = s[i:j]
                if t.count("1") == k and (
                    not ans or j - i < len(ans) or (j - i == len(ans) and t < ans)
                ):
                    ans = t
        return ans

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n)

        assert self.shortestBeautifulSubstring('100011001', 3) == '11001'
        assert self.shortestBeautifulSubstring('1011', 2) == '11'
        assert self.shortestBeautifulSubstring('000', 1) == ''
