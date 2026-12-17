class Solution:
    def encode(self, s: str) -> str:
        n = len(s)
        dp = [[""] * (n + 1) for _ in range(n)]
        for length in range(1, n + 1):
            for i in range(n - length + 1):
                j = i + length
                part = best = s[i:j]
                if length >= 5:
                    period = (part + part).find(part, 1)
                    if period < length:
                        candidate = f"{length//period}[{dp[i][i+period]}]"
                        if len(candidate) < len(best):
                            best = candidate
                    for mid in range(i + 1, j):
                        if len(dp[i][mid]) + len(dp[mid][j]) < len(best):
                            best = dp[i][mid] + dp[mid][j]
                dp[i][j] = best
        return dp[0][n]

    def run(self):
        # Time Complexity: O(n^4) including string copies
        # Space Complexity: O(n^3)

        assert self.encode("aaaaa") == "5[a]"
        assert self.encode("aaaa") == "aaaa"
        assert self.encode("ababababab") == "5[ab]"
        assert self.encode("aabcaabcd") == "2[aabc]d"
