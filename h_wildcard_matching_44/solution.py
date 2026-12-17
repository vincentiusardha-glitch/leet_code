class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = [True]
        for token in p:
            dp.append(dp[-1] and token == "*")
        for c in s:
            prev = dp
            dp = [False]
            for j, token in enumerate(p, 1):
                if token == "*":
                    dp.append(dp[-1] or prev[j])
                else:
                    dp.append(prev[j - 1] and token in (c, "?"))
        return dp[-1]

    def run(self):
        # Time Complexity: O((m+1) * (n+1))
        # Space Complexity: O(n) for pattern length n

        assert self.isMatch("aaab", "*b") == True
        assert self.isMatch("", "?") == False
        assert self.isMatch("abc", "a?*") == True
        assert self.isMatch("", "**") == True
