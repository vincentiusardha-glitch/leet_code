class Solution:
    def countPalindromicSubsequences(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in s]
        next_same = [n] * n
        prev_same = [-1] * n
        last = {}
        for i, c in enumerate(s):
            if c in last:
                prev_same[i] = last[c]
                next_same[last[c]] = i
            last[c] = i
        for i in reversed(range(n)):
            dp[i][i] = 1
            for j in range(i + 1, n):
                inner = dp[i + 1][j - 1]
                if s[i] != s[j]:
                    value = dp[i + 1][j] + dp[i][j - 1] - inner
                else:
                    a, b = next_same[i], prev_same[j]
                    # Remove duplicates already wrapped by the same inner endpoints.
                    value = 2 * inner + (
                        2 if a > b else 1 if a == b else -dp[a + 1][b - 1]
                    )
                dp[i][j] = value % 1000000007
        return dp[0][-1]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.countPalindromicSubsequences("bccb") == 6
        assert self.countPalindromicSubsequences("aaa") == 3
        assert self.countPalindromicSubsequences("abcd") == 4
